import json

session_file = r"c:\Users\smc_guest\Documents\Program\uploads\session_data.json"

with open(session_file, "r", encoding="utf-8") as f:
    records = json.load(f)

for r in records:
    if r["id"] == "FORM_011":
        r["status"] = "verified"
        r["confidence"] = 1.0
        r["flag_reason"] = ""
        r["answers"] = {
            # Part 1 (Scale 1-5)
            "P1_Q1": "3", "P1_Q2": "3", "P1_Q3": "3", "P1_Q4": "3", "P1_Q5": "3",
            "P1_Q6": "3", "P1_Q7": "3", "P1_Q8": "3", "P1_Q9": "4", "P1_Q10": "4",
            "P1_Q11": "3", "P1_Q12": "3", "P1_Q13": "3", "P1_Q14": "3", "P1_Q15": "4",
            "P1_Q16": "4", "P1_Q17": "4", "P1_Q18": "4", "P1_Q19": "3", "P1_Q20": "3",
            "P1_Q21": "5",

            # Part 2 (Scale 1-4)
            "P2_Q1": "3", "P2_Q2": "3", "P2_Q3": "3", "P2_Q4": "4", "P2_Q5": "4",
            "P2_Q6": "4", "P2_Q7": "3", "P2_Q8": "3", "P2_Q9": "3", "P2_Q10": "3",
            "P2_Q11": "3", "P2_Q12": "3", "P2_Q13": "3", "P2_Q14": "3", "P2_Q15": "3",
            "P2_Q16": "3", "P2_Q17": "3", "P2_Q18": "3", "P2_Q19": "3", "P2_Q20": "3",
            "P2_Q21": "3", "P2_Q22": "3", "P2_Q23": "4", "P2_Q24": "4", "P2_Q25": "3",
            "P2_Q26": "4", "P2_Q27": "4",

            # Part 3 (Dual Rating: Self / Others)
            "P3_Q1_Self": "3", "P3_Q1_Others": "3",
            "P3_Q2_Self": "3", "P3_Q2_Others": "3",
            "P3_Q3_Self": "3", "P3_Q3_Others": "4",
            "P3_Q4_Self": "4", "P3_Q4_Others": "4",
            "P3_Q5_Self": "3", "P3_Q5_Others": "4",
            "P3_Q6_Self": "3", "P3_Q6_Others": "4",
            "P3_Q7_Self": "3", "P3_Q7_Others": "4",
            "P3_Q8_Self": "3", "P3_Q8_Others": "4",
            "P3_Q9_Self": "3", "P3_Q9_Others": "4",
            "P3_Q10_Self": "3", "P3_Q10_Others": "4",
            "P3_Q11_Self": "3", "P3_Q11_Others": "4",
            "P3_Q12_Self": "3", "P3_Q12_Others": "4",
            "P3_Q13_Self": "3", "P3_Q13_Others": "4",
            "P3_Q14_Self": "3", "P3_Q14_Others": "4",
            "P3_Q15_Self": "3", "P3_Q15_Others": "4",
            "P3_Q16_Self": "3", "P3_Q16_Others": "4",
            "P3_Q17_Self": "3", "P3_Q17_Others": "4",
            "P3_Q18_Self": "4", "P3_Q18_Others": "4"
        }

with open(session_file, "w", encoding="utf-8") as f:
    json.dump(records, f, ensure_ascii=False, indent=2)

print("Successfully corrected FORM_011 answers in session_data.json.")
