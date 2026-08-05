import json

session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

p1_gt = ["3","3","2","4","2","3","3","3","4","3","2","3","2","3","4","3","4","4","2","3","5"]
p2_gt = ["3","2","2","4","4","4","3","3","3","2","3","3","4","3","2","3","2","2","3","3","2","3","4","4","3","4","4"]

with open(session_file, "r", encoding="utf-8") as f:
    records = json.load(f)

for r in records:
    if r["id"] == "FORM_011":
        r["status"] = "verified"
        r["confidence"] = 1.0
        r["flag_reason"] = ""
        
        # Update Part 1
        for idx, val in enumerate(p1_gt, 1):
            r["answers"][f"P1_Q{idx}"] = val
            
        # Update Part 2
        for idx, val in enumerate(p2_gt, 1):
            r["answers"][f"P2_Q{idx}"] = val

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("Updated FORM_011 with user ground-truth answers!")
