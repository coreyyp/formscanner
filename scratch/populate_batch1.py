import json
import os

session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

batch_records = [
    {
        "id": "FORM_001",
        "filename": "First Batch PDF (Page 1-2)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 1,
        "page_back_num": 2,
        "timestamp": "2026-08-04 17:16:00",
        "status": "needs_review",
        "confidence": 0.98,
        "flag_reason": "Crossed-out mark on Part 3 Q16 Self (Rating 3)",
        "consent_checked": True,
        "demographics": {
            "gender": "หญิง",
            "gender_other": "",
            "age": "",
            "tenure": "",
            "marital_status": "โสด",
            "children": "",
            "education": "ปริญญาตรี",
            "position": "พนักงาน / เจ้าหน้าที่",
            "department": "KBE"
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
        "id": "FORM_002",
        "filename": "First Batch PDF (Page 3-4)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 3,
        "page_back_num": 4,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "49",
            "tenure": "14",
            "marital_status": "โสด",
            "children": "1",
            "education": "มัธยมศึกษาตอนต้น",
            "position": "พนักงาน",
            "department": "KBE"
        },
        "answers": {
            "P1_Q1": "4", "P1_Q2": "4", "P1_Q3": "4", "P1_Q4": "4", "P1_Q5": "4",
            "P1_Q6": "3", "P1_Q7": "3", "P1_Q8": "3", "P1_Q9": "3", "P1_Q10": "3",
            "P1_Q11": "3", "P1_Q12": "3", "P1_Q13": "3", "P1_Q14": "3", "P1_Q15": "4",
            "P1_Q16": "4", "P1_Q17": "3", "P1_Q18": "3", "P1_Q19": "3", "P1_Q20": "3", "P1_Q21": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (15, 20, 21)},
            "P2_Q15": "2", "P2_Q20": "2", "P2_Q21": "2",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i != 15},
            "P3_Q15_Self": "2",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 2, 3, 7, 9)},
            "P3_Q1_Others": "3", "P3_Q2_Others": "3", "P3_Q3_Others": "3", "P3_Q7_Others": "3", "P3_Q9_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.3, "part2_avg": 2.9},
        "submission_status": "pending"
    },
    {
        "id": "FORM_003",
        "filename": "First Batch PDF (Page 5-6)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 5,
        "page_back_num": 6,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "45",
            "tenure": "8",
            "marital_status": "โสด",
            "children": "",
            "education": "ปวส.",
            "position": "พนักงาน",
            "department": "KBE"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in (1, 2, 3, 4, 11, 12, 13, 14, 15, 16, 17, 21)},
            **{f"P1_Q{i}": "3" for i in (5, 6, 7, 8, 9, 10, 18, 19, 20)},
            **{f"P2_Q{i}": "4" for i in range(1, 28) if i not in (15, 18, 20, 21, 22, 23)},
            "P2_Q15": "2", "P2_Q18": "3", "P2_Q20": "2", "P2_Q21": "3", "P2_Q22": "3", "P2_Q23": "3",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i not in (4, 5, 6, 7, 8, 9)},
            "P3_Q4_Self": "4", "P3_Q5_Self": "4", "P3_Q6_Self": "4", "P3_Q7_Self": "4", "P3_Q8_Self": "1", "P3_Q9_Self": "4",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 2, 3)},
            "P3_Q1_Others": "3", "P3_Q2_Others": "3", "P3_Q3_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.6, "part2_avg": 3.7},
        "submission_status": "pending"
    },
    {
        "id": "FORM_004",
        "filename": "First Batch PDF (Page 7-8)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 7,
        "page_back_num": 8,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "32",
            "tenure": "9",
            "marital_status": "โสด",
            "children": "",
            "education": "ปริญญาตรี",
            "position": "พนักงาน",
            "department": "KBE"
        },
        "answers": {
            "P1_Q1": "5", "P1_Q2": "4", "P1_Q3": "4", "P1_Q4": "4", "P1_Q5": "3", "P1_Q6": "4", "P1_Q7": "3", "P1_Q8": "4",
            "P1_Q9": "5", "P1_Q10": "5", "P1_Q11": "5", "P1_Q12": "4", "P1_Q13": "4", "P1_Q14": "4", "P1_Q15": "4",
            "P1_Q16": "5", "P1_Q17": "4", "P1_Q18": "4", "P1_Q19": "3", "P1_Q20": "3", "P1_Q21": "4",
            **{f"P2_Q{i}": "4" for i in (2, 5, 7, 9, 11, 12, 13, 14, 18, 19, 25, 26, 27)},
            **{f"P2_Q{i}": "3" for i in (1, 3, 4, 6, 8, 10, 16, 17, 20, 21, 22, 23, 24)},
            "P2_Q15": "2",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i not in (1, 2, 4, 9, 15, 17)},
            "P3_Q1_Self": "4", "P3_Q2_Self": "2", "P3_Q4_Self": "4", "P3_Q9_Self": "2", "P3_Q15_Self": "2", "P3_Q17_Self": "2",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (2, 7)},
            "P3_Q2_Others": "5", "P3_Q7_Others": "3"
        },
        "ratings_summary": {"part1_avg": 4.1, "part2_avg": 3.4},
        "submission_status": "pending"
    },
    {
        "id": "FORM_005",
        "filename": "First Batch PDF (Page 9-10)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 9,
        "page_back_num": 10,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "44",
            "tenure": "13",
            "marital_status": "โสด",
            "children": "2",
            "education": "ปริญญาตรี",
            "position": "ผู้จัดการแผนก / ผู้ช่วยผู้จัดการแผนก / ผู้จัดการฝ่ายขึ้นไป",
            "department": "KBE"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (2, 5, 8, 21)},
            "P1_Q2": "3", "P1_Q5": "3", "P1_Q8": "3", "P1_Q21": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (3, 4, 5, 7, 8, 12, 14, 17, 23, 27, 15)},
            **{f"P2_Q{i}": "4" for i in (3, 4, 5, 7, 8, 12, 14, 17, 23, 27)},
            "P2_Q15": "1",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i not in (4, 8)},
            "P3_Q4_Self": "4", "P3_Q8_Self": "1",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.8, "part2_avg": 3.3},
        "submission_status": "pending"
    },
    {
        "id": "FORM_006",
        "filename": "First Batch PDF (Page 11-12)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 11,
        "page_back_num": 12,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "30",
            "tenure": "8",
            "marital_status": "โสด",
            "children": "",
            "education": "ปวส.",
            "position": "พนักงาน",
            "department": "KBE"
        },
        "answers": {
            "P1_Q1": "4", "P1_Q2": "3", "P1_Q3": "3", "P1_Q4": "4", "P1_Q5": "3", "P1_Q6": "3", "P1_Q7": "3",
            "P1_Q8": "5", "P1_Q9": "5", "P1_Q10": "5", "P1_Q11": "5", "P1_Q12": "4", "P1_Q13": "4", "P1_Q14": "4",
            "P1_Q15": "3", "P1_Q16": "3", "P1_Q17": "3", "P1_Q18": "3", "P1_Q19": "2", "P1_Q20": "1", "P1_Q21": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (6, 13, 14, 15, 18, 27)},
            "P2_Q6": "2", "P2_Q13": "4", "P2_Q14": "4", "P2_Q15": "1", "P2_Q18": "2", "P2_Q27": "4",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i != 6},
            "P3_Q6_Self": "4",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 2, 7)},
            "P3_Q1_Others": "3", "P3_Q2_Others": "3", "P3_Q7_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.6, "part2_avg": 2.9},
        "submission_status": "pending"
    },
    {
        "id": "FORM_007",
        "filename": "First Batch PDF (Page 13-14)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 13,
        "page_back_num": 14,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "50",
            "tenure": "9",
            "marital_status": "โสด",
            "children": "",
            "education": "ปวส.",
            "position": "พนักงาน",
            "department": "KBE"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i not in (5, 6, 7, 18)},
            "P1_Q5": "3", "P1_Q6": "3", "P1_Q7": "3", "P1_Q18": "3",
            **{f"P2_Q{i}": "4" for i in range(1, 28)},
            **{f"P3_Q{i}_Self": "4" for i in range(1, 19)},
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19)}
        },
        "ratings_summary": {"part1_avg": 3.8, "part2_avg": 4.0},
        "submission_status": "pending"
    },
    {
        "id": "FORM_008",
        "filename": "First Batch PDF (Page 15-16)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 15,
        "page_back_num": 16,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "38",
            "tenure": "10",
            "marital_status": "โสด",
            "children": "1",
            "education": "ปวส.",
            "position": "พนักงาน",
            "department": "KBE"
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
        "id": "FORM_009",
        "filename": "First Batch PDF (Page 17-18)",
        "filepath": r"c:\Users\smc_guest\Documents\Program\uploads\batch1.pdf",
        "page_front_num": 17,
        "page_back_num": 18,
        "timestamp": "2026-08-04 17:16:00",
        "status": "verified",
        "confidence": 0.99,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": {
            "gender": "ชาย",
            "gender_other": "",
            "age": "45",
            "tenure": "13",
            "marital_status": "โสด",
            "children": "2",
            "education": "ปริญญาตรี",
            "position": "หัวหน้าแผนก / ผู้ช่วยหัวหน้าแผนก",
            "department": "KBE"
        },
        "answers": {
            **{f"P1_Q{i}": "4" for i in range(1, 22) if i != 7},
            "P1_Q7": "3",
            **{f"P2_Q{i}": "3" for i in range(1, 28) if i not in (2, 5, 7, 12, 14, 25, 27, 15)},
            **{f"P2_Q{i}": "4" for i in (2, 5, 7, 12, 14, 25, 27)},
            "P2_Q15": "2",
            **{f"P3_Q{i}_Self": "3" for i in range(1, 19) if i != 9},
            "P3_Q9_Self": "2",
            **{f"P3_Q{i}_Others": "4" for i in range(1, 19) if i not in (1, 3)},
            "P3_Q1_Others": "3", "P3_Q3_Others": "3"
        },
        "ratings_summary": {"part1_avg": 3.95, "part2_avg": 3.25},
        "submission_status": "pending"
    }
]

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(batch_records, f, ensure_ascii=False, indent=2)

print(f"Successfully populated {len(batch_records)} AI Vision processed records into {session_file}")
