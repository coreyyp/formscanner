import fitz
import os
import json

pdf_path = r"c:\Users\smc_guest\Documents\Program\uploads\forms_batch1.PDF"
preview_dir = r"c:\Users\smc_guest\Documents\Program\uploads\previews"
session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

os.makedirs(preview_dir, exist_ok=True)

# 1. Render all 18 pages to PNGs
doc = fitz.open(pdf_path)
print(f"Opened PDF with {doc.page_count} pages.")

for i in range(0, doc.page_count, 2):
    person_idx = (i // 2) + 1
    rec_id = f"FORM_{person_idx:03d}"
    
    # Front page (page i)
    page_front = doc[i]
    pix_front = page_front.get_pixmap(dpi=150)
    front_path = os.path.join(preview_dir, f"{rec_id}_front.png")
    pix_front.save(front_path)
    print(f"Saved {front_path}")

    # Back page (page i+1)
    if i + 1 < doc.page_count:
        page_back = doc[i + 1]
        pix_back = page_back.get_pixmap(dpi=150)
        back_path = os.path.join(preview_dir, f"{rec_id}_back.png")
        pix_back.save(back_path)
        print(f"Saved {back_path}")

doc.close()

# 2. Update session_data.json filepath references
if os.path.exists(session_file):
    with open(session_file, "r", encoding="utf-8") as f:
        records = json.load(f)
        
    for r in records:
        r["filepath"] = pdf_path
        
    with open(session_file, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    print(f"Updated {len(records)} records in {session_file}")
