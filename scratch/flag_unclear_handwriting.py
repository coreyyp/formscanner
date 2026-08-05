import json

session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

with open(session_file, "r", encoding="utf-8") as f:
    records = json.load(f)

for r in records:
    if r["id"] == "FORM_007":
        r["status"] = "needs_review"
        r["confidence"] = 0.50
        r["flag_reason"] = "Part 4: Unclear / scribbled handwritten age (Requires human verification)"
        r["demographics"]["age"] = ""  # Set to blank/unclear so user can enter the correct age or leave blank

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("Successfully flagged FORM_007 for unclear handwritten age review.")
