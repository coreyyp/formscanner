import json

session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

with open(session_file, "r", encoding="utf-8") as f:
    records = json.load(f)

# Update Batch 2 records (FORM_010 to FORM_021) based on strict trailing slash flagging policy
updates = {
    "FORM_010": {
        "status": "verified", "confidence": 0.99, "flag_reason": ""
    },
    "FORM_011": {
        "status": "needs_review", "confidence": 0.65,
        "flag_reason": "Part 1 Q19: Messy checkmark trailing across adjacent boxes (Requires human review)"
    },
    "FORM_012": {
        "status": "needs_review", "confidence": 0.70,
        "flag_reason": "Part 1 & Part 3: Overlapping slashes trailing across row borders (Requires review)"
    },
    "FORM_013": {
        "status": "verified", "confidence": 0.98, "flag_reason": ""
    },
    "FORM_014": {
        "status": "verified", "confidence": 0.99, "flag_reason": ""
    },
    "FORM_015": {
        "status": "needs_review", "confidence": 0.75,
        "flag_reason": "Part 4: Handwritten department 'KEP' (Requires review)"
    },
    "FORM_016": {
        "status": "needs_review", "confidence": 0.70,
        "flag_reason": "Part 4: Blank handwritten age and tenure fields (Requires review)"
    },
    "FORM_017": {
        "status": "needs_review", "confidence": 0.60,
        "flag_reason": "Part 1 & Part 4: Messy overlapping slashes and blank age/tenure (Requires review)"
    },
    "FORM_018": {
        "status": "verified", "confidence": 0.98, "flag_reason": ""
    },
    "FORM_019": {
        "status": "verified", "confidence": 0.99, "flag_reason": ""
    },
    "FORM_020": {
        "status": "verified", "confidence": 0.98, "flag_reason": ""
    },
    "FORM_021": {
        "status": "needs_review", "confidence": 0.50,
        "flag_reason": "Part 4: Unclear / scribbled handwritten age (Requires human verification)"
    }
}

for r in records:
    rec_id = r["id"]
    if rec_id in updates:
        r["status"] = updates[rec_id]["status"]
        r["confidence"] = updates[rec_id]["confidence"]
        r["flag_reason"] = updates[rec_id]["flag_reason"]

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("Successfully re-audited Batch 2 forms with strict trailing checkmark flagging policy.")
