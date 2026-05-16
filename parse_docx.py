import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def parse_docx(filename):
    # Namespaces
    ns = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    }
    
    with zipfile.ZipFile(filename) as docx:
        tree = ET.fromstring(docx.read('word/document.xml'))
        
        paragraphs = []
        
        for p in tree.findall('.//w:p', ns):
            para_text = ""
            for r in p.findall('.//w:r', ns):
                text_elem = r.find('.//w:t', ns)
                if text_elem is not None and text_elem.text:
                    text = text_elem.text
                    
                    # Check formatting
                    is_marked = False
                    rPr = r.find('.//w:rPr', ns)
                    if rPr is not None:
                        bold = rPr.find('.//w:b', ns)
                        highlight = rPr.find('.//w:highlight', ns)
                        color = rPr.find('.//w:color', ns)
                        
                        if bold is not None:
                            is_marked = True
                        if highlight is not None:
                            is_marked = True
                        if color is not None:
                            # if color is not auto or black
                            val = color.get('{' + ns['w'] + '}val')
                            if val and val.lower() not in ['000000', 'auto']:
                                is_marked = True
                                
                    if is_marked:
                        para_text += f"[MARK]{text}[/MARK]"
                    else:
                        para_text += text
            if para_text.strip():
                paragraphs.append(para_text.strip())
                
    return paragraphs

if __name__ == "__main__":
    if len(sys.argv) > 1:
        fname = sys.argv[1]
    else:
        fname = "دراسة جدوي مشروع.docx"
    
    outname = fname + ".txt"
    paras = parse_docx(fname)
    with open(outname, 'w', encoding='utf-8') as f:
        for p in paras:
            f.write(p + "\n")
    print(f"Extracted {len(paras)} paragraphs to {outname}")
