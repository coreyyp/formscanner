import sys, os
sys.path.append(r"c:\Users\smc_guest\Documents\Program")
import form_mapper
import form_submitter

record = {
    "id": "FORM_TEST_DASHBOARD_LIVE",
    "filename": "Dashboard Multi-Page Verification",
    "consent_checked": True,
    "demographics": {
        "gender": "ชาย",
        "age": "28",
        "tenure": "3",
        "marital_status": "โสด",
        "children": "",
        "education": "ปริญญาตรี",
        "position": "เจ้าหน้าที่",
        "department": "ENG"
    },
    "answers": {
        **{f"P1_Q{i}": "5" for i in range(1, 22)},
        **{f"P2_Q{i}": "4" for i in range(1, 28)},
        **{f"P3_Q{i}_Self": "5" for i in range(1, 19)},
        **{f"P3_Q{i}_Others": "5" for i in range(1, 19)}
    }
}

payload = form_mapper.build_google_form_payload(record)
print("Submitting record across all 4 section pages to Google Forms...")
success = form_submitter.submit_google_form(payload)
print("Live Submission Status:", "SUCCESS (All 4 Section Pages Recorded!)" if success else "FAILED")
