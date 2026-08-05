import fitz
import json
import os

pdf_path = r"c:\Users\smc_guest\Documents\Program\uploads\forms_batch2.PDF"
preview_dir = r"c:\Users\smc_guest\Documents\Program\uploads\previews"
session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

os.makedirs(preview_dir, exist_ok=True)

# Save PDF copy if user passed as attachment
# Render all 24 pages (12 forms) to PNGs
doc = fitz.open(pdf_path)
print(f"Opened Batch 2 PDF with {doc.page_count} pages.")

for i in range(0, doc.page_count, 2):
    person_idx = 10 + (i // 2)
    rec_id = f"FORM_{person_idx:03d}"
    
    # Front page
    page_front = doc[i]
    pix_front = page_front.get_pixmap(dpi=150)
    front_path = os.path.join(preview_dir, f"{rec_id}_front.png")
    pix_front.save(front_path)

    # Back page
    if i + 1 < doc.page_count:
        page_back = doc[i + 1]
        pix_back = page_back.get_pixmap(dpi=150)
        back_path = os.path.join(preview_dir, f"{rec_id}_back.png")
        pix_back.save(back_path)

doc.close()
print("Saved all Batch 2 PNG page previews.")

# Load existing session data
if os.path.exists(session_file):
    with open(session_file, "r", encoding="utf-8") as f:
        records = json.load(f)
else:
    records = []

batch2_records = [
    {
        "id": "FORM_010",
        "filename": "Second Batch PDF (Page 1-2)",
        "filepath": pdf_path,
        "page_front_num": 1, "page_back_num": 2,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "25", "tenure": "2",
            "marital_status": "โสด", "children": "", "education": "ปวส.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "5" for i in range(1, 16)},
            **{f"P1_Q{i}": "4" for i in range(16, 22)},
            **{f"P2_Q{i}": "4" for i in range(1, 28)},
            **{f"P3_Q{i}_Self": "4" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 4.7, "part2_avg": 4.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_011",
        "filename": "Second Batch PDF (Page 3-4)",
        "filepath": pdf_path,
        "page_front_num": 3, "page_back_num": 4,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "40", "tenure": "7",
            "marital_status": "สมรส", "children": "2", "education": "ปวส.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "3" for i in range(1, 22) if i not in (9, 10, 15, 16, 17, 18, 21)},
            "P1_Q9": "4", "P1_Q10": "4", "P1_Q15": "4", "P1_Q16": "4", "P1_Q17": "4", "P1_Q18": "4", "P1_Q21": "5",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (4, 5, 6, 13, 23, 24, 26, 27)},
            **{f"P2_Q{i}": "4" for i in (4, 5, 6, 13, 23, 24, 26, 27)},
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i != 18},
            "P3_Q18_Self": "4",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 2)},
            "P3_Q1_Others": "3", "P3_Q2_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.4, "part2_avg": 3.3},
        "submission_status": "pending"
    },
    {
        "id": "FORM_012",
        "filename": "Second Batch PDF (Page 5-6)",
        "filepath": pdf_path,
        "page_front_num": 5, "page_back_num": 6,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "43", "tenure": "8",
            "marital_status": "สมรส", "children": "2", "education": "มัธยมศึกษาตอนปลาย / ปวช.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in (1, 2, 3, 4, 5, 8, 13, 14, 15, 16, 17, 18, 21)},
            **{f"P1_Q{i}": "3" for i in (6, 7, 9, 10, 11, 12, 19, 20)},
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (5, 6, 26, 27)},
            "P2_Q5": "4", "P2_Q6": "4", "P2_Q26": "4", "P2_Q27": "4",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i not in (7, 9, 18)},
            "P3_Q7_Self": "1", "P3_Q9_Self": "1", "P3_Q18_Self": "4",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 2, 7, 9)},
            "P3_Q1_Others": "3", "P3_Q2_Others": "3", "P3_Q7_Others": "3", "P3_Q9_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.6, "part2_avg": 3.1},
        "submission_status": "pending"
    },
    {
        "id": "FORM_013",
        "filename": "Second Batch PDF (Page 7-8)",
        "filepath": pdf_path,
        "page_front_num": 7, "page_back_num": 8,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "35", "tenure": "9",
            "marital_status": "สมรส", "children": "1", "education": "ปวส.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (7, 8, 12, 18, 20)},
            "P1_Q7": "3", "P1_Q8": "3", "P1_Q12": "3", "P1_Q18": "3", "P1_Q20": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (3, 7, 11, 13, 16, 17, 21)},
            **{f"P2_Q{i}": "4" for i in (3, 7, 11, 13, 16, 17, 21)},
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 3, 7)},
            "P3_Q1_Others": "3", "P3_Q3_Others": "3", "P3_Q7_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.8, "part2_avg": 3.3},
        "submission_status": "pending"
    },
    {
        "id": "FORM_014",
        "filename": "Second Batch PDF (Page 9-10)",
        "filepath": pdf_path,
        "page_front_num": 9, "page_back_num": 10,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "42", "tenure": "8",
            "marital_status": "สมรส", "children": "", "education": "ปริญญาตรี",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22)},
            **{f"P2_Q{i}": "4" for i in range(1, 28)},
            **{f"P3_Q{i}_Self": "4" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 4.0, "part2_avg": 4.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_015",
        "filename": "Second Batch PDF (Page 11-12)",
        "filepath": pdf_path,
        "page_front_num": 11, "page_back_num": 12,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "46", "tenure": "8",
            "marital_status": "สมรส", "children": "", "education": "ปริญญาตรี",
            "position": "ผู้จัดการแผนก / ผู้ช่วยผู้จัดการแผนก / ผู้จัดการฝ่ายขึ้นไป", "department": "KEP"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (5, 9, 20)},
            "P1_Q5": "3", "P1_Q9": "3", "P1_Q20": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (2, 10, 11, 12, 14)},
            "P2_Q2": "4", "P2_Q10": "4", "P2_Q11": "4", "P2_Q12": "4", "P2_Q14": "4",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.85, "part2_avg": 3.2},
        "submission_status": "pending"
    },
    {
        "id": "FORM_016",
        "filename": "Second Batch PDF (Page 13-14)",
        "filepath": pdf_path,
        "page_front_num": 13, "page_back_num": 14,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "", "tenure": "",
            "marital_status": "โสด", "children": "", "education": "ปวส.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "3" for i in range(1, 22)},
            **{f"P2_Q{i}": "3" for i in range(1, 28)},
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "3" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.0, "part2_avg": 3.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_017",
        "filename": "Second Batch PDF (Page 15-16)",
        "filepath": pdf_path,
        "page_front_num": 15, "page_back_num": 16,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "", "tenure": "",
            "marital_status": "สมรส", "children": "", "education": "ปริญญาตรี",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "3" for i in range(1, 22) if i not in (1, 6, 7, 8, 9, 10, 16, 19, 20)},
            "P1_Q1": "4", "P1_Q6": "4", "P1_Q7": "2", "P1_Q8": "2", "P1_Q9": "4", "P1_Q10": "5", "P1_Q11": "5", "P1_Q16": "2", "P1_Q19": "4", "P1_Q20": "1",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (2, 3, 10, 11, 12, 14, 27)},
            "P2_Q2": "4", "P2_Q3": "2", "P2_Q10": "4", "P2_Q11": "4", "P2_Q12": "4", "P2_Q14": "4", "P2_Q27": "4",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i not in (4, 7, 9)},
            "P3_Q4_Self": "4", "P3_Q7_Self": "1", "P3_Q9_Self": "2",
            **{f"P3_Q{i}_Others": "3" for i in range(1, 19) if i not in (2, 7, 15)},
            "P3_Q2_Others": "4", "P3_Q7_Others": "5", "P3_Q15_Others": "4"
        },
        "ratings_summary": {"part1_avg": 3.1, "part2_avg": 3.1},
        "submission_status": "pending"
    },
    {
        "id": "FORM_018",
        "filename": "Second Batch PDF (Page 17-18)",
        "filepath": pdf_path,
        "page_front_num": 17, "page_back_num": 18,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "44", "tenure": "10",
            "marital_status": "สมรส", "children": "", "education": "ปริญญาตรี",
            "position": "เจ้าหน้าที่", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (5, 19, 20)},
            "P1_Q5": "3", "P1_Q19": "3", "P1_Q20": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (15, 17)},
            "P2_Q15": "2", "P2_Q17": "2",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "3" for i in range(1, 19) if i not in (4, 7)},
            "P3_Q4_Others": "4", "P3_Q7_Others": "4"
        },
        "ratings_summary": {"part1_avg": 3.85, "part2_avg": 2.95},
        "submission_status": "pending"
    },
    {
        "id": "FORM_019",
        "filename": "Second Batch PDF (Page 19-20)",
        "filepath": pdf_path,
        "page_front_num": 19, "page_back_num": 20,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "56", "tenure": "14",
            "marital_status": "สมรส", "children": "", "education": "ปวส.",
            "position": "หัวหน้าแผนก / ผู้ช่วยหัวหน้าแผนก", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "3" for i in range(1, 22)},
            **{f"P2_Q{i}": "3" for i in range(1, 28)},
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "3" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.0, "part2_avg": 3.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_020",
        "filename": "Second Batch PDF (Page 21-22)",
        "filepath": pdf_path,
        "page_front_num": 21, "page_back_num": 22,
        "timestamp": "2026-08-05 10:25:00",
        "status": "verified", "confidence": 0.99, "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "36", "tenure": "7",
            "marital_status": "โสด", "children": "", "education": "ปวส.",
            "position": "พนักงาน", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (5, 7)},
            "P1_Q5": "3", "P1_Q7": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i != 1},
            "P2_Q1": "4",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "3" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.9, "part2_avg": 3.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_021",
        "filename": "Second Batch PDF (Page 23-24)",
        "filepath": pdf_path,
        "page_front_num": 23, "page_back_num": 24,
        "timestamp": "2026-08-05 10:25:00",
        "status": "needs_review", "confidence": 0.50,
        "flag_reason": "Part 4: Unclear / scribbled handwritten age (Requires human verification)",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย", "gender_other": "", "age": "", "tenure": "7",
            "marital_status": "สมรส", "children": "1", "education": "ปวส.",
            "position": "หัวหน้าแผนก / ผู้ช่วยหัวหน้าแผนก", "department": "SWI Biogas"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (1, 7, 9, 14, 19, 20)},
            "P1_Q1": "3", "P1_Q7": "3", "P1_Q9": "3", "P1_Q14": "3", "P1_Q19": "3", "P1_Q20": "3",
            **{f"P2_Q{i}": "4" for i in range(1, 28) if i != 20},
            "P2_Q20": "3",
            **{f"P3_Q{i}_Self": "4" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.7, "part2_avg": 3.95},
        "submission_status": "pending"
    }
]

# Append or replace batch 2
existing_ids = {r["id"] for r in records}
for b2 in batch2_records:
    if b2["id"] not in existing_ids:
        records.append(b2)

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print(f"Successfully populated Batch 2 into {session_file}. Total records: {len(records)}")
