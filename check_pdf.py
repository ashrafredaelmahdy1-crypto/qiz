import fitz
import json

def check_pdf():
    doc = fitz.open("4_6046234683321097474.pdf")
    page = doc[0]
    
    # get text as dictionary
    text_dict = page.get_text("dict")
    
    blocks = text_dict["blocks"]
    
    output = []
    for b in blocks:
        if "lines" in b:
            for l in b["lines"]:
                for s in l["spans"]:
                    text = s["text"].strip()
                    if text:
                        output.append({
                            "text": text,
                            "color": f"#{s['color']:06x}",
                            "flags": s["flags"],
                            "font": s["font"],
                            "size": round(s["size"], 1)
                        })
                        
    # save output to json for inspection
    with open("pdf_sample.json", "w", encoding="utf-8") as f:
        json.dump(output[:50], f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    check_pdf()
