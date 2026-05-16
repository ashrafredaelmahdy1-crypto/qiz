import json

def generate_html():
    with open('qa.json', 'r', encoding='utf-8') as f:
        qa_list = json.load(f)
        
    html = """<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>أسئلة دراسة الجدوى</title>
    <link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        :root {
            --primary: #4F46E5;
            --primary-light: #818CF8;
            --success: #10B981;
            --success-light: #D1FAE5;
            --danger: #EF4444;
            --danger-light: #FEE2E2;
            --bg-color: #0f172a;
            --card-bg: rgba(30, 41, 59, 0.7);
            --text-main: #F8FAFC;
            --text-muted: #94A3B8;
        }

        body {
            font-family: 'Tajawal', sans-serif;
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
            color: var(--text-main);
            margin: 0;
            padding: 40px 20px;
            min-height: 100vh;
            background-attachment: fixed;
        }

        .container {
            max-width: 900px;
            margin: 0 auto;
        }

        header {
            text-align: center;
            margin-bottom: 50px;
            animation: fadeInDown 0.8s ease-out;
        }

        h1 {
            font-size: 3rem;
            font-weight: 800;
            background: linear-gradient(to right, #818CF8, #C084FC);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 0 0 15px 0;
            text-shadow: 0 10px 30px rgba(79, 70, 229, 0.3);
        }
        
        .subtitle {
            color: var(--text-muted);
            font-size: 1.2rem;
            font-weight: 500;
        }

        .question-block {
            background: var(--card-bg);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.05);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.2);
            transform: translateY(0);
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            animation: fadeInUp 0.6s ease-out backwards;
        }

        .question-block:hover {
            transform: translateY(-5px);
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
            border-color: rgba(255, 255, 255, 0.1);
        }

        .question-text {
            font-size: 1.4rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 25px;
            line-height: 1.6;
            display: flex;
            align-items: flex-start;
            gap: 15px;
        }

        .q-num {
            background: linear-gradient(135deg, var(--primary), var(--primary-light));
            color: white;
            padding: 5px 15px;
            border-radius: 12px;
            font-size: 1.1rem;
            box-shadow: 0 4px 15px rgba(79, 70, 229, 0.4);
            white-space: nowrap;
        }

        .choices-grid {
            display: flex;
            flex-direction: column;
            gap: 12px;
        }

        .choice {
            display: flex;
            align-items: center;
            padding: 16px 20px;
            background: rgba(15, 23, 42, 0.6);
            border: 2px solid rgba(255, 255, 255, 0.05);
            border-radius: 14px;
            cursor: pointer;
            transition: all 0.3s ease;
            font-size: 1.1rem;
            font-weight: 500;
            color: var(--text-muted);
            position: relative;
            overflow: hidden;
        }

        .choice:hover:not(.disabled) {
            background: rgba(30, 41, 59, 0.9);
            border-color: var(--primary-light);
            color: white;
            transform: scale(1.01);
        }

        .choice.correct {
            background: rgba(16, 185, 129, 0.1) !important;
            border-color: var(--success) !important;
            color: var(--success) !important;
        }

        .choice.wrong {
            background: rgba(239, 68, 68, 0.1) !important;
            border-color: var(--danger) !important;
            color: var(--danger) !important;
        }

        .choice.disabled {
            pointer-events: none;
            opacity: 0.8;
        }

        .icon {
            margin-left: 15px;
            width: 24px;
            height: 24px;
            display: flex;
            align-items: center;
            justify-content: center;
            border-radius: 50%;
            border: 2px solid currentcolor;
            transition: all 0.3s ease;
        }

        .correct .icon {
            background: var(--success);
            color: white;
            border-color: var(--success);
        }
        
        .correct .icon::before {
            content: "\\f00c";
            font-family: "Font Awesome 6 Free";
            font-weight: 900;
            font-size: 12px;
        }

        .wrong .icon {
            background: var(--danger);
            color: white;
            border-color: var(--danger);
        }

        .wrong .icon::before {
            content: "\\f00d";
            font-family: "Font Awesome 6 Free";
            font-weight: 900;
            font-size: 12px;
        }

        /* Animations */
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-30px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .progress-bar {
            position: fixed;
            top: 0;
            left: 0;
            height: 4px;
            background: linear-gradient(to right, #818CF8, #C084FC);
            width: 0%;
            z-index: 1000;
            transition: width 0.3s ease;
        }

        @media (max-width: 768px) {
            .question-block {
                padding: 20px;
            }
            h1 {
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>
    <div class="progress-bar" id="progressBar"></div>
    <div class="container">
        <header>
            <h1>اختبار دراسة الجدوى</h1>
            <div class="subtitle">قم باختيار الإجابة الصحيحة لكل سؤال</div>
        </header>
"""
    for i, qa in enumerate(qa_list, 1):
        html += f'        <div class="question-block" id="q{i}" style="animation-delay: {min(i*0.1, 1)}s">\n'
        html += f'            <div class="question-text"><span class="q-num">س {i}</span> <span>{qa["question"]}</span></div>\n'
        html += '            <div class="choices-grid">\n'
        for j, c in enumerate(qa['choices']):
            is_correct = 'true' if c['marked'] else 'false'
            html += f'                <div class="choice" onclick="checkAnswer(this, {is_correct})">\n'
            html += f'                    <span class="icon"></span>\n'
            html += f'                    <span>{c["text"]}</span>\n'
            html += f'                </div>\n'
        html += '            </div>\n'
        html += f'        </div>\n'
        
    html += """    </div>

    <script>
        let totalQuestions = document.querySelectorAll('.question-block').length;
        let answeredQuestions = 0;

        function updateProgress() {
            answeredQuestions++;
            let progress = (answeredQuestions / totalQuestions) * 100;
            document.getElementById('progressBar').style.width = progress + '%';
        }

        function checkAnswer(element, isCorrect) {
            let choicesGrid = element.parentElement;
            let choices = choicesGrid.querySelectorAll('.choice');
            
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
            
            updateProgress();
        }

        // Add smooth scrolling to viewport
        window.addEventListener('scroll', () => {
            const blocks = document.querySelectorAll('.question-block');
            blocks.forEach(block => {
                const rect = block.getBoundingClientRect();
                if(rect.top < window.innerHeight && rect.bottom > 0) {
                    block.style.opacity = '1';
                    block.style.transform = 'translateY(0)';
                }
            });
        });
    </script>
</body>
</html>"""

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

if __name__ == "__main__":
    generate_html()
    print("HTML file generated successfully.")
