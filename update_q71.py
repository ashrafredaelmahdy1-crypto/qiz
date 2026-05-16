import json

def update():
    with open('qa.json', 'r', encoding='utf-8') as f:
        qa_list = json.load(f)
        
    q = qa_list[70]
    
    # Update choices
    for c in q['choices']:
        if "البحوث التجارية" in c['text']:
            c['marked'] = True
        else:
            c['marked'] = False
            
    with open('qa.json', 'w', encoding='utf-8') as f:
        json.dump(qa_list, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    update()
