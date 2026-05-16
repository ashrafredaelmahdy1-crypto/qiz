import fitz

def dump_pdf_text():
    doc = fitz.open("4_6046234683321097474.pdf")
    with open("pdf_full.txt", "w", encoding="utf-8") as f:
        for page_idx in range(len(doc)):
            page = doc[page_idx]
            text_dict = page.get_text("dict")
            for b in text_dict["blocks"]:
                if "lines" in b:
                    for l in b["lines"]:
                        line_text = ""
                        for s in l["spans"]:
                            t = s["text"].strip()
                            if t:
                                color = f"#{s['color']:06x}"
                                if color not in ["#000000", "#ffffff"]:
                                    line_text += f" [{color}] {t} [/{color}] "
                                else:
                                    line_text += t + " "
                        if line_text.strip():
                            f.write(line_text.strip() + "\n")
            f.write("\n--- PAGE BREAK ---\n\n")

if __name__ == "__main__":
    dump_pdf_text()
