import requests
import re
import json

url = "https://docs.google.com/forms/d/e/1FAIpQLScOgVh0mJhDDvcEpwKb_DXkvxTfhS5uZ_Ehr-X3_r7hIMHQKA/viewform"
resp = requests.get(url)
html = resp.text

print(f"Downloaded HTML page length: {len(html)} bytes.")

# Extract FB_PUBLIC_LOAD_DATA_
match = re.search(r'FB_PUBLIC_LOAD_DATA_\s*=\s*(.*?);</script>', html, re.DOTALL)
if match:
    raw_json = match.group(1)
    data = json.loads(raw_json)
    
    # Save raw data to file
    with open("scratch/live_fb_public_data.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("Successfully extracted FB_PUBLIC_LOAD_DATA_ to scratch/live_fb_public_data.json")
    
    # Also extract fbzx hidden input token
    fbzx_match = re.search(r'name="fbzx"\s+value="(-?\d+)"', html)
    if fbzx_match:
        print("Live fbzx token:", fbzx_match.group(1))
else:
    print("Could not find FB_PUBLIC_LOAD_DATA_ in HTML.")
