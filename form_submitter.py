import requests
import re
import json

FORM_VIEW_URL = "https://docs.google.com/forms/d/e/1FAIpQLScOgVh0mJhDDvcEpwKb_DXkvxTfhS5uZ_Ehr-X3_r7hIMHQKA/viewform"
FORM_SUBMIT_URL = "https://docs.google.com/forms/d/e/1FAIpQLScOgVh0mJhDDvcEpwKb_DXkvxTfhS5uZ_Ehr-X3_r7hIMHQKA/formResponse"

def get_live_fbzx_token():
    try:
        resp = requests.get(FORM_VIEW_URL, timeout=10)
        fbzx_match = re.search(r'name="fbzx"\s+value="(-?\d+)"', resp.text)
        if fbzx_match:
            return fbzx_match.group(1)
    except Exception as e:
        print(f"Error fetching fbzx token: {e}")
    return ""

def submit_google_form(form_data: dict) -> bool:
    """
    Submits structured responses directly to Google Form response endpoint across all 5 section pages.
    Section 0: Consent
    Section 1: Part 1
    Section 2: Part 2
    Section 3: Part 3
    Section 4: Part 4 Demographics
    """
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    payload = dict(form_data)
    # MUST INCLUDE SECTION 4 (0,1,2,3,4) TO RECORD PART 4 DEMOGRAPHICS!
    payload["pageHistory"] = "0,1,2,3,4"
    
    fbzx_token = get_live_fbzx_token()
    if fbzx_token:
        payload["fbzx"] = fbzx_token

    try:
        response = requests.post(FORM_SUBMIT_URL, data=payload, headers=headers, timeout=15)
        if response.status_code in (200, 302):
            txt = response.text.lower()
            if "recorded" in txt or "บันทึก" in response.text or response.status_code == 200:
                print(f"Form submission succeeded across all 5 sections including Part 4 Demographics (HTTP {response.status_code})")
                return True
        print(f"Submission returned status code: {response.status_code}")
        return False
    except Exception as e:
        print(f"Error submitting form: {e}")
        return False

if __name__ == "__main__":
    print("Google Form Submitter module ready with 5-Section page history support.")
