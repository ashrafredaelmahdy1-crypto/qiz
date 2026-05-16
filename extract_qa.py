import zipfile
import xml.etree.ElementTree as ET
import json

def extract_qa(docx_filename):
    ns = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    }
    
    with zipfile.ZipFile(docx_filename) as docx:
        tree = ET.fromstring(docx.read('word/document.xml'))
        
        qa_list = []
        current_question = None
        
        for tr in tree.findall('.//w:tr', ns):
            tcs = tr.findall('./w:tc', ns)
            
            # Extract text from all cells
            cells = []
            for tc in tcs:
                # get text
                texts = []
                for p in tc.findall('.//w:p', ns):
                    for r in p.findall('.//w:r', ns):
                        t = r.find('.//w:t', ns)
                        if t is not None and t.text:
                            texts.append(t.text)
                cell_text = "".join(texts).strip()
                
                # get shading
                is_marked = False
                tcPr = tc.find('./w:tcPr', ns)
                if tcPr is not None:
                    shd = tcPr.find('./w:shd', ns)
                    if shd is not None:
                        fill = shd.get('{' + ns['w'] + '}fill')
                        if fill and fill.lower() not in ['auto', '000000', 'ffffff']:
                            is_marked = True
                
                if cell_text:
                    cells.append({'text': cell_text, 'marked': is_marked})
            
            # heuristics to decide if it's a question or choices
            # A row with 1 long text cell is likely a question
            if len(cells) == 1 and not cells[0]['marked']:
                if current_question is not None and current_question['choices']:
                    qa_list.append(current_question)
                current_question = {'question': cells[0]['text'], 'choices': []}
            elif len(cells) > 1 and current_question is not None:
                current_question['choices'].extend(cells)
            elif len(cells) == 1 and current_question is not None and current_question.get('question'):
                 # Could be choices spread over multiple rows, e.g. true/false on separate rows or similar
                 current_question['choices'].extend(cells)
            elif len(cells) == 1 and cells[0]['marked']:
                 # standalone marked cell?
                 if current_question:
                     current_question['choices'].extend(cells)
                     
        if current_question is not None and current_question['choices']:
            qa_list.append(current_question)
            
    return qa_list

if __name__ == "__main__":
    fname = "دراسة جدوي مشروع.docx"
    qa_list = extract_qa(fname)
    
    # Save as JSON
    with open('qa.json', 'w', encoding='utf-8') as f:
        json.dump(qa_list, f, ensure_ascii=False, indent=4)
    
    # Save as text
    with open('qa.txt', 'w', encoding='utf-8') as f:
        for i, qa in enumerate(qa_list, 1):
            f.write(f"س {i}: {qa['question']}\n")
            for c in qa['choices']:
                mark = "[X]" if c['marked'] else "[ ]"
                f.write(f"   {mark} {c['text']}\n")
            f.write("\n")
    
    print(f"Extracted {len(qa_list)} questions.")
