from flask import Flask, render_template, request, jsonify, send_file, send_from_directory
import os
import json
import time
import cv2
import numpy as np
import pandas as pd
from werkzeug.utils import secure_filename
import omr_processor
import form_submitter
import form_mapper

try:
    import fitz  # PyMuPDF
except ImportError:
    fitz = None

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads')
app.config['PREVIEW_FOLDER'] = os.path.join(os.path.dirname(__file__), 'uploads', 'previews')
app.config['DB_FILE'] = os.path.join(os.path.dirname(__file__), 'uploads', 'session_data.json')
app.config['TEST_LOG_FILE'] = os.path.join(os.path.dirname(__file__), 'uploads', 'test_submission_payloads.json')
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max upload

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['PREVIEW_FOLDER'], exist_ok=True)

def load_session_data():
    if os.path.exists(app.config['DB_FILE']):
        try:
            with open(app.config['DB_FILE'], 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading session db: {e}")
    return []

def save_session_data(data):
    try:
        with open(app.config['DB_FILE'], 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving session db: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/records', methods=['GET'])
def get_records():
    records = load_session_data()
    return jsonify(records)

@app.route('/api/next_form_id', methods=['GET'])
def get_next_form_id():
    records = load_session_data()
    max_num = 0
    for r in records:
        rec_id = r.get("id", "")
        if rec_id.startswith("FORM_"):
            try:
                num = int(rec_id.replace("FORM_", ""))
                if num > max_num: max_num = num
            except ValueError:
                pass
    next_id = f"FORM_{max_num + 1:03d}"
    return jsonify({"next_id": next_id})

@app.route('/api/add_rapid_record', methods=['POST'])
def add_rapid_record():
    records = load_session_data()
    data = request.json or {}
    
    rec_id = data.get("id") or f"FORM_{len(records)+1:03d}"
    filename = data.get("filename") or "Manual Rapid Entry"
    
    new_record = {
        "id": rec_id,
        "filename": filename,
        "filepath": os.path.join(app.config['UPLOAD_FOLDER'], "forms_batch1.PDF"),
        "page_front_num": 1,
        "page_back_num": 2,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "status": "verified",
        "confidence": 1.0,
        "flag_reason": "",
        "consent_checked": True,
        "demographics": data.get("demographics", {}),
        "answers": data.get("answers", {}),
        "ratings_summary": {"part1_avg": 4.0, "part2_avg": 4.0},
        "submission_status": "pending"
    }
    
    records = [r for r in records if r["id"] != rec_id]
    records.append(new_record)
    save_session_data(records)
    
    return jsonify({"success": True, "record": new_record, "total": len(records)})

@app.route('/api/unarchive_record/<record_id>', methods=['POST'])
def unarchive_record(record_id):
    records = load_session_data()
    for record in records:
        if record["id"] == record_id:
            record["submission_status"] = "pending"
            save_session_data(records)
            return jsonify({"success": True, "record": record})
    return jsonify({"error": "Record not found"}), 404

@app.route('/api/preview/<record_id>/<side>')
def get_actual_page_preview(record_id, side):
    records = load_session_data()
    target_file = f"{record_id}_{side}.png"
    target_path = os.path.join(app.config['PREVIEW_FOLDER'], target_file)
    
    if os.path.exists(target_path):
        return send_from_directory(app.config['PREVIEW_FOLDER'], target_file)
        
    record = next((r for r in records if r["id"] == record_id), None)
    if record and fitz:
        pdf_path = record.get("filepath", "")
        if not os.path.exists(pdf_path):
            pdf_path = os.path.join(app.config['UPLOAD_FOLDER'], "forms_batch1.PDF")
            
        if os.path.exists(pdf_path):
            try:
                doc = fitz.open(pdf_path)
                page_num = record.get("page_front_num", 1) if side == 'front' else record.get("page_back_num", 2)
                page_idx = max(0, page_num - 1)
                
                if page_idx < doc.page_count:
                    page = doc[page_idx]
                    pix = page.get_pixmap(dpi=150)
                    pix.save(target_path)
                    doc.close()
                    return send_from_directory(app.config['PREVIEW_FOLDER'], target_file)
                doc.close()
            except Exception as e:
                print(f"Error rendering preview: {e}")
            
    fallback_file = "FORM_001_front.png"
    fallback_path = os.path.join(app.config['PREVIEW_FOLDER'], fallback_file)
    if os.path.exists(fallback_path):
        return send_from_directory(app.config['PREVIEW_FOLDER'], fallback_file)

    return jsonify({"error": "Preview image not found"}), 404

@app.route('/api/delete_record/<record_id>', methods=['DELETE'])
def delete_record(record_id):
    records = load_session_data()
    updated = [r for r in records if r["id"] != record_id]
    save_session_data(updated)
    return jsonify({"success": True, "remaining": len(updated)})

@app.route('/api/clear_all', methods=['POST'])
def clear_all():
    save_session_data([])
    return jsonify({"success": True, "remaining": 0})

@app.route('/api/update_record/<record_id>', methods=['POST'])
def update_record(record_id):
    records = load_session_data()
    data = request.json
    for record in records:
        if record["id"] == record_id:
            record["demographics"] = data.get("demographics", record["demographics"])
            record["consent_checked"] = data.get("consent_checked", True)
            record["answers"] = data.get("answers", record.get("answers", {}))
            record["status"] = "verified"
            record["confidence"] = 1.0
            record["flag_reason"] = ""
            save_session_data(records)
            return jsonify({"success": True, "record": record})
    return jsonify({"error": "Record not found"}), 404

@app.route('/api/submit_batch', methods=['POST'])
def submit_batch():
    records = load_session_data()
    req_data = request.json or {}
    is_test_mode = req_data.get("test_mode", True)
    
    pending_records = [r for r in records if r.get("submission_status") != "submitted"]
    if not pending_records:
        return jsonify({"success": True, "submitted": 0, "message": "No pending records to submit."})
        
    simulated_payloads = []
    submitted_count = 0
    
    for record in pending_records:
        payload = form_mapper.build_google_form_payload(record)

        simulated_payloads.append({
            "record_id": record["id"],
            "filename": record["filename"],
            "mapped_entry_count": len(payload),
            "payload_data": payload
        })

        if not is_test_mode:
            success = form_submitter.submit_google_form(payload)
            if success:
                record["submission_status"] = "submitted"
                submitted_count += 1
            else:
                record["submission_status"] = "failed"

    with open(app.config['TEST_LOG_FILE'], 'w', encoding='utf-8') as f:
        json.dump({
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "mode": "TEST_MODE_DRY_RUN" if is_test_mode else "LIVE_MODE",
            "total_pending_forms": len(pending_records),
            "simulated_payloads": simulated_payloads
        }, f, ensure_ascii=False, indent=2)

    if not is_test_mode:
        save_session_data(records)

    return jsonify({
        "success": True,
        "mode": "TEST_MODE" if is_test_mode else "LIVE_MODE",
        "processed_count": len(pending_records),
        "submitted": submitted_count if not is_test_mode else len(pending_records),
        "test_log_file": app.config['TEST_LOG_FILE'],
        "sample_payload": simulated_payloads[0] if simulated_payloads else {}
    })

@app.route('/api/export_excel', methods=['GET'])
def export_excel():
    records = load_session_data()
    if not records:
        return jsonify({"error": "No data to export"}), 400
        
    flat_data = []
    for r in records:
        item = {
            "ID": r["id"],
            "Filename": r["filename"],
            "Consent Checked": r.get("consent_checked", True),
            "Confidence": r["confidence"],
            "Status": r["status"],
            "Flag Reason": r.get("flag_reason", ""),
            "Gender": r["demographics"].get("gender", ""),
            "Gender Other Text": r["demographics"].get("gender_other", ""),
            "Age": r["demographics"].get("age", ""),
            "Tenure": r["demographics"].get("tenure", ""),
            "Marital Status": r["demographics"].get("marital_status", ""),
            "Children": r["demographics"].get("children", ""),
            "Education": r["demographics"].get("education", ""),
            "Position": r["demographics"].get("position", ""),
            "Department": r["demographics"].get("department", ""),
            "Submission Status": r["submission_status"]
        }
        flat_data.append(item)
        
    df = pd.DataFrame(flat_data)
    excel_path = os.path.join(app.config['UPLOAD_FOLDER'], "survey_batch_results.xlsx")
    df.to_excel(excel_path, index=False)
    
    return send_file(excel_path, as_attachment=True, download_name="survey_batch_results.xlsx")

if __name__ == '__main__':
    print("Starting Survey Processing Web Dashboard on http://localhost:5000")
    app.run(host='0.0.0.0', port=5000, debug=True)
