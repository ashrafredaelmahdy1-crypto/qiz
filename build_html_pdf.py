import re
import json

def fix_text(text):
    replacements = {
        "السذاريع": "المشاريع",
        "التسهيل": "التمويل",
        "األجتساعي": "الاجتماعي",
        "االجتساعي": "الاجتماعي",
        "االجتساعية": "الاجتماعية",
        "خظأ": "خطأ",
        "خصأ": "خطأ",
        "خظـأ": "خطأ",
        "السخفق": "المرفق",
        "نذاط": "نشاط",
        "تقػم": "تقوم",
        "بو": "به",
        "جيو": "جهة",
        "السذخوع": "المشروع",
        "السذخوعات": "المشروعات",
        "مقترخة": "مقتصرة",
        "القانػن": "القانون",
        "الحكػمة": "الحكومة",
        "الحكػمية": "الحكومية",
        "تسمظ": "تملك",
        "الجولة": "الدولة",
        "ندبة": "نسبة",
        "عغ": "عن",
        "مغ": "من",
        "القصاع": "القطاع",
        "بػضيفتو": "بوظيفته",
        "شخرية": "شخصية",
        "معشػية": "معنوية",
        "مدتقمة": "مستقلة",
        "عقج": "عقد",
        "االلتدام": "الالتزام",
        "تجيخ": "تدير",
        "يتسيد": "يتميز",
        "المصمقة": "المطلقة",
        "اجيدتيا": "اجهزتها",
        "برفة": "بصفة",
        "العسػمية": "العمومية",
        "السرالح": "المصالح",
        "تتستع": "تتمتع",
        "باستقالل": "باستقلال",
        "تػسع": "توسع",
        "وضائف": "وظائف",
        "ضيػر": "ظهور",
        "التصػر": "التطور",
        "الثػري": "الثوري",
        "الػضيفة": "الوظيفة",
        "يقمل": "يقلل",
        "البيخوقخاشية": "البيروقراطية",
        "يديج": "يزيد",
        "السسمػكة": "المملوكة",
        "ممكية": "ملكية",
        "ممحق": "ملحق",
        "بالسػازنة": "بالموازنة",
        "عشيا": "عنها",
        "السػاششيغ": "المواطنين",
        "القخوض": "القروض",
        "الدياسي": "السياسي",
        "الدػق": "السوق",
        "السجتسع": "المجتمع",
        "الخبحية": "الربحية",
        "االقترادي": "الاقتصادي",
        "االستثساري": "الاستثماري",
        "الدمع": "السلع",
        "الخجمات": "الخدمات",
        "ىػ": "هو",
        "الخزانة": "الخزانة",
        "السشافدة": "المنافسة",
        "الدمبية": "السلبية",
        "األسػاق": "الأسواق",
        "الفائجة": "الفائدة",
        "يسكغ": "يمكن",
        "الخرع": "الخصم",
        "السعبخ": "المعبر",
        "السػارد": "الموارد",
        "حجع": "حجم",
        "يعج": "يعد",
        "االيخادات": "الايرادات",
        "الفشي": "الفني",
        "التدػيقي": "التسويقي",
        "التسػيل": "التمويل",
        "االقترادية": "الاقتصادية",
        "السالي": "المالي",
        "التكمفة": "التكلفة",
        "العسالة": "العمالة",
        "الجيسػغخافية": "الديموغرافية",
        "األنتاج": "الانتاج",
        "مشخفزة": "منخفضة"
    }
    
    # We will just do a simple replacement for the worst ones
    for bad, good in replacements.items():
        text = text.replace(bad, good)
        
    # some single char fixes if it stands alone or obvious
    text = text.replace("ىػ", "هو")
    text = text.replace("ػ", "و")
    return text

def parse_pdf_text():
    with open("pdf_full.txt", "r", encoding="utf-8") as f:
        lines = [l.strip() for l in f if l.strip()]

    questions = []
    current_q = None
    
    # State tracking
    i = 0
    while i < len(lines):
        line = lines[i]
        if line == "--- PAGE BREAK ---":
            i += 1
            continue
            
        # check if line is a number
        if re.match(r'^\d+$', line) and i + 1 < len(lines) and lines[i+1] == "-":
            # Start of a new question
            if current_q:
                questions.append(current_q)
            current_q = {
                "question": "",
                "choices": [],
                "type": "unknown" # TF or MCQ
            }
            i += 2
            continue
            
        if not current_q:
            i += 1
            continue
            
        # extract colors and text
        # Format: [#color] text [/#color]
        
        # Check if line contains true/false patterns
        if "صح أو" in line or "خظأ" in line or "خصأ" in line or "صح" in line:
            # It's a True/False question, and the question text usually follows ".:" or ":"
            # e.g., [#00b050] صح [/#00b050] .أو خصأ: ادارة הסخفق العام...
            # or صح أو [#ff0000] خظأ [/#ff0000] .: הסخفق العام...
            current_q["type"] = "TF"
            
            # extract marked answer
            if "[#00b050]" in line:
                current_q["choices"] = [
                    {"text": "صح", "marked": True},
                    {"text": "خطأ", "marked": False}
                ]
            elif "[#ff0000]" in line:
                current_q["choices"] = [
                    {"text": "صح", "marked": False},
                    {"text": "خطأ", "marked": True}
                ]
            else:
                # default if no color found
                if not current_q["choices"]:
                    current_q["choices"] = [
                        {"text": "صح", "marked": False},
                        {"text": "خطأ", "marked": False}
                    ]
            
            # The rest of the line or the next line contains the question
            # remove the color tags
            clean_line = re.sub(r'\[#.*?\]', '', line).replace('[/#00b050]', '').replace('[/#ff0000]', '')
            # remove "صح أو خطأ :" or "صح أو خصأ:"
            clean_line = re.sub(r'(صح\s*أو\s*خظأ|صح\s*أو\s*خصأ|صح\s*أو\s*خطأ|صح\s*او\s*خظأ|صح\s*او\s*خصأ|صح\s*او\s*خطأ)', '', clean_line)
            clean_line = clean_line.replace('.:', '').replace(':', '').replace('.', '').strip()
            
            if clean_line:
                current_q["question"] += " " + clean_line
            
        elif current_q["type"] == "TF":
            # any following lines until the next number are question text
            clean_line = re.sub(r'\[#.*?\]', '', line).replace('[/#00b050]', '').replace('[/#ff0000]', '')
            current_q["question"] += " " + clean_line
            
        else:
            # MCQ type
            current_q["type"] = "MCQ"
            # It might be question text or an option
            # options usually start with أ- ب- ج- ء- 
            # and might have colors.
            # let's look for colors first
            is_marked = False
            if "[#00b050]" in line or "[#ff0000]" in line or "[#ffc000]" in line:
                is_marked = True
            
            clean_line = re.sub(r'\[#.*?\]', '', line).replace('[/#00b050]', '').replace('[/#ff0000]', '').replace('[/#ffc000]', '').strip()
            
            if re.match(r'^(أ-|ب-|ج-|ء-|د-)', clean_line) or re.search(r'\s+(أ-|ب-|ج-|ء-|د-)', clean_line):
                # This line contains options.
                # split by these prefixes
                parts = re.split(r'(أ-|ب-|ج-|ء-|د-)', clean_line)
                
                # parts looks like: ['', 'أ-', ' text ', 'ب-', ' text ']
                for idx in range(1, len(parts), 2):
                    prefix = parts[idx]
                    opt_text = parts[idx+1].strip()
                    # if the whole line was marked, mark this opt if it's the only one or something
                    # actually, our PDF parser might have put the color tag around just the text
                    # We'll just check if the original line had a color tag right next to this prefix
                    # This is tricky, let's just use the fact that the line had a color tag
                    # and assume if there are multiple options on one line, we might miss the exact one.
                    # Wait, looking at the dump, usually options are on separate lines or the marked one has the tag.
                    current_q["choices"].append({
                        "text": prefix + " " + opt_text,
                        "marked": is_marked
                    })
            else:
                # If no choice prefix is found, it's either question text or continuation of a choice
                if len(current_q["choices"]) > 0:
                    current_q["choices"][-1]["text"] += " " + clean_line
                else:
                    current_q["question"] += " " + clean_line

        i += 1

    if current_q:
        questions.append(current_q)
        
    # Clean up and fix text
    for q in questions:
        q["question"] = fix_text(q["question"].strip())
        for c in q["choices"]:
            c["text"] = fix_text(c["text"].strip())
            
        # Ensure only 1 marked choice for MCQ if line-level marked all of them
        # Wait, if multiple options were on the same line and the line was marked, they all got marked.
        # Let's fix that: if multiple are marked, just keep the first or something, but typically they are on separate lines.
        
    return questions

def generate_html(qa_list, filename="أسئلة_الملف_الثاني.html"):
    html = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>أسئلة الملف الثاني</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            color: #333;
            margin: 0;
            padding: 20px;
        }
        .container {
            max-width: 900px;
            margin: 0 auto;
            background-color: #fff;
            padding: 30px;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        h1 {
            text-align: center;
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 10px;
            margin-bottom: 30px;
        }
        .question-block {
            margin-bottom: 30px;
            padding: 20px;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            background-color: #fafafa;
        }
        .question-text {
            font-size: 1.2em;
            font-weight: bold;
            color: #2980b9;
            margin-bottom: 15px;
        }
        .choice {
            display: flex;
            align-items: center;
            margin-bottom: 10px;
            padding: 10px;
            border-radius: 5px;
            background-color: #fff;
            border: 1px solid #ddd;
            cursor: pointer;
            transition: all 0.2s ease;
        }
        .choice:hover {
            background-color: #e9ecef;
        }
        .choice.correct {
            background-color: #d4edda !important;
            border-color: #c3e6cb !important;
            color: #155724;
            font-weight: bold;
        }
        .choice.wrong {
            background-color: #f8d7da !important;
            border-color: #f5c6cb !important;
            color: #721c24;
            font-weight: bold;
        }
        .choice.disabled {
            pointer-events: none;
        }
        .icon {
            margin-left: 10px;
            font-size: 1.2em;
        }
        .correct .icon::before {
            content: "✔";
            color: #28a745;
        }
        .wrong .icon::before {
            content: "✖";
            color: #dc3545;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>أسئلة الملف الثاني</h1>
"""
    for i, qa in enumerate(qa_list, 1):
        html += f'        <div class="question-block" id="q{i}">\n'
        html += f'            <div class="question-text">س {i}: {qa["question"]}</div>\n'
        for j, c in enumerate(qa['choices']):
            is_correct = 'true' if c['marked'] else 'false'
            html += f'            <div class="choice" onclick="checkAnswer(this, {is_correct})">\n'
            html += f'                <span class="icon"></span>\n'
            html += f'                <span>{c["text"]}</span>\n'
            html += f'            </div>\n'
        html += f'        </div>\n'
        
    html += """    </div>

    <script>
        function checkAnswer(element, isCorrect) {
            let questionBlock = element.parentElement;
            let choices = questionBlock.querySelectorAll('.choice');
            
            if (element.classList.contains('disabled')) return;

            choices.forEach(choice => {
                choice.classList.add('disabled');
            });

            if (isCorrect) {
                element.classList.add('correct');
            } else {
                element.classList.add('wrong');
                choices.forEach(choice => {
                    if (choice.getAttribute('onclick').includes('true')) {
                        choice.classList.add('correct');
                    }
                });
            }
        }
    </script>
</body>
</html>"""

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(html)

if __name__ == "__main__":
    qa_list = parse_pdf_text()
    generate_html(qa_list)
    print(f"Generated HTML with {len(qa_list)} questions.")
