# 📝 FormScanner - Rapid OMR & Google Form Submitter

FormScanner is a high-speed web application designed to process, verify, and submit large batches of paper survey forms (up to 900+) directly into Google Forms.

---

## ⚡ Key Features

- **⌨️ Rapid Manual Digit String Entry**:
  - High-speed numerical string input for Part 1 (21 digits), Part 2 (27 digits), Part 3 Self (18 digits), and Part 3 Others (18 digits).
  - Live digit breakdown badges (`Q1: 3`, `Q2: 4`...) and digit count progress indicator.
  - Keyboard `Enter ↵` submit for continuous, rapid entry without touching the mouse.
- **📌 Master Batch Department Selector**:
  - Automatically locks and defaults your selected department across all newly entered survey forms.
- **🔴 Direct Google Form Submitter Engine**:
  - Dynamically builds and submits full HTTP POST payloads directly to Google Form endpoints.
  - Supports **5-Section Multi-Page Navigation** (`pageHistory: 0,1,2,3,4`) and live `fbzx` session tokens.
- **🧪 Test Mode / Live Mode Switch**:
  - Toggle between **Test Mode** (logs full payload payloads to `uploads/test_submission_payloads.json` without sending HTTP requests) and **Live Mode**.
- **📦 Archive & Un-archive Support**:
  - Submitted entries automatically move into the **Archive**.
  - Includes an **`↩️ Un-archive`** button to restore forms back to pending whenever needed.
- **📊 Excel Export**:
  - One-click export of all survey responses into a structured `.xlsx` spreadsheet.

---

## 🚀 Getting Started

### 1. Requirements
- Python 3.10+
- Flask, requests, pandas, openpyxl

### 2. Quick Local Start
```bash
# Install dependencies
pip install -r requirements.txt

# Start local server
python app.py
```
Open **`http://localhost:5000`** in your browser.

---

## 🌐 Deploying Online (Free Cloud Hosting)

To allow team members to access the dashboard online from anywhere:

1. **Render.com**:
   - Create a free account at [render.com](https://render.com).
   - Click **New +** -> **Web Service**.
   - Connect this GitHub repository: `https://github.com/coreyyp/formscanner`.
   - Set Build Command: `pip install -r requirements.txt`
   - Set Start Command: `gunicorn app:app`
   - Click **Create Web Service**! You will get a live `https://formscanner.onrender.com` URL to share with your team.

2. **Railway.app** or **PythonAnywhere**:
   - Simply link this repository — both will detect `Procfile` and `requirements.txt` automatically!
