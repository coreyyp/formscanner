import requests

short_url = "https://forms.gle/PoGfa594QpC6uaBJ8"
resp = requests.get(short_url, allow_redirects=True)
print("Final Resolved URL:", resp.url)

if "/viewform" in resp.url:
    response_url = resp.url.replace("/viewform", "/formResponse")
    print("Correct Google Form Response Endpoint:", response_url)
