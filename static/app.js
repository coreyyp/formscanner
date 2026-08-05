const TRANSLATIONS = {
    th: {
        nav_review: "ตรวจสอบข้อมูล",
        nav_submit: "ส่งแบบสำรวจ",
        target_form: "Google Form Target",
        header_title: "ตารางตรวจสอบและแก้ไขข้อมูลแบบสำรวจ",
        header_subtitle: "ระบบคีย์ข้อมูลด้วย Digit String สำหรับแบบสำรวจ 900 ชุด",
        btn_clear_all: "ลบข้อมูลทั้งหมด",
        btn_export: "ส่งออก Excel",
        btn_quick_submit: "ส่งแบบสำรวจที่ยังไม่ได้ส่ง",
        stat_total: "แบบสำรวจทั้งหมด",
        stat_verified: "ผ่านการตรวจสอบ",
        stat_flagged: "รอการตรวจสอบ",
        stat_submitted: "คลังเก็บข้อมูล (ส่งแล้ว)",
        table_title: "ตารางตรวจสอบข้อมูลแบบสำรวจ",
        filter_all: "ยังไม่ได้ส่งทั้งหมด",
        filter_flagged: "🟡 รอตรวจสอบ",
        filter_verified: "🟢 ผ่านอัตโนมัติ",
        filter_archive: "📦 คลังเก็บข้อมูล (ส่งแล้ว)",
        col_id: "รหัสชุด (ID)",
        col_filename: "ชื่อไฟล์ / แผนก",
        col_consent: "การยินยอม",
        col_confidence: "ความเชื่อมั่น",
        col_age: "อายุ",
        col_tenure: "อายุงาน",
        col_status: "สถานะ & จุดที่ต้องตรวจทาน",
        col_action: "การจัดการ",
        submit_heading: "ระบบส่งข้อมูลอัตโนมัติเข้า Google Form",
        submit_target: "ปลายทาง",
        consent_notice_text: "ระบบจะติ๊ก \"รับทราบและยินยอม\" (Consent) อัตโนมัติทุกชุดข้อมูล",
        ready_label: "รายการรอส่ง",
        btn_start_batch: "เริ่มส่งแบบสำรวจชุดที่ยังไม่ได้ส่ง",
        log_ready: "[System] พร้อมใช้งาน - กรุณากดปุ่มเพื่อเริ่มส่งข้อมูลชุดที่ยังไม่ได้ส่ง",
        modal_title: "แก้ไขคำตอบรายข้อ (Individual Response Editor)",
        modal_fields_title: "ข้อมูลแบบสำรวจ (แก้ไขได้รายข้อ)",
        modal_consent_label: "ยินยอมเงื่อนไข (Consent Checkbox)",
        modal_gender_label: "เพศ (Sex Checkbox):",
        modal_gender_other_label: "เพศ (ระบุ อื่น ๆ):",
        modal_age_label: "อายุ (เขียนมือ):",
        modal_tenure_label: "อายุงาน (เขียนมือ):",
        modal_status_label: "สถานภาพ (Status):",
        modal_children_label: "จำนวนบุตร (เขียนมือ):",
        modal_edu_label: "ระดับการศึกษา (Education):",
        modal_position_label: "ระดับตำแหน่งงาน (Position):",
        modal_dept_label: "ฝ่าย (Department Checkbox):",
        part1_title: "ส่วนที่ 1: ประเมินความผูกพัน (คะแนน 1-5 หรือ เว้นว่าง)",
        part2_title: "ส่วนที่ 2: ประเมินพฤติกรรมและวัฒนธรรม (คะแนน 1-4 หรือ เว้นว่าง)",
        part3_title: "ส่วนที่ 3: ตนเอง และ คนส่วนใหญ่ในองค์กร (คะแนน 1-5 หรือ เว้นว่าง)",
        part4_title: "ส่วนที่ 4: ข้อมูลส่วนบุคคล (Personal Info)",
        status_single: "โสด (Single)",
        status_married: "สมรส (Married)",
        status_separated: "แยกกันอยู่ (Separated)",
        btn_cancel: "ยกเลิก",
        btn_save: "บันทึกข้อมูล",
        opt_blank: "[ Blank / ไม่ได้ตอบ (Skipped) ]",
        score: "คะแนน"
    },
    en: {
        nav_review: "Data Review",
        nav_submit: "Batch Submit",
        target_form: "Google Form Target",
        header_title: "Survey Data Review & Response Editor",
        header_subtitle: "Rapid Digit String Entry for 900 paper survey forms",
        btn_clear_all: "Clear All Data",
        btn_export: "Export Excel",
        btn_quick_submit: "Submit Pending Batch",
        stat_total: "Total Forms",
        stat_verified: "Verified Forms",
        stat_flagged: "Needs Review",
        stat_submitted: "Archived (Submitted)",
        table_title: "Survey Response Data Review",
        filter_all: "All Pending",
        filter_flagged: "🟡 Needs Review",
        filter_verified: "🟢 Clear",
        filter_archive: "📦 Archive (Submitted)",
        col_id: "Form ID",
        col_filename: "Batch / File Label",
        col_consent: "Consent",
        col_confidence: "Confidence",
        col_age: "Age",
        col_tenure: "Tenure",
        col_status: "Status",
        col_action: "Action",
        submit_heading: "Google Form Batch Submitter Engine",
        submit_target: "Target Form",
        consent_notice_text: "All responses will default to 'Consent & Acknowledge' automatically.",
        ready_label: "Pending Unsubmitted",
        btn_start_batch: "Submit Pending Batch to Google Form",
        log_ready: "[System] System Ready - Click button to initiate pending batch submission",
        modal_title: "Individual Response Editor",
        modal_fields_title: "Extracted Question Fields (Editable)",
        modal_consent_label: "Acknowledge & Consent Checkbox",
        modal_gender_label: "Sex (Checkbox):",
        modal_gender_other_label: "Sex (Specify Other):",
        modal_age_label: "Age:",
        modal_tenure_label: "Tenure:",
        modal_status_label: "Marital Status:",
        modal_children_label: "Number of Children:",
        modal_edu_label: "Education Level:",
        modal_position_label: "Position Level:",
        modal_dept_label: "Department (Checkbox):",
        part1_title: "Part 1: Engagement (Scale 1-5 or Blank)",
        part2_title: "Part 2: Behavior & Culture (Scale 1-4 or Blank)",
        part3_title: "Part 3: Self & Others Rating (Scale 1-5 or Blank)",
        part4_title: "Part 4: Demographics (Personal Info)",
        status_single: "Single",
        status_married: "Married",
        status_separated: "Separated",
        btn_cancel: "Cancel",
        btn_save: "Save Changes",
        opt_blank: "[ Blank / Unanswered (Skipped) ]",
        score: "Rating"
    }
};

let currentLang = 'en';
let activeRecordId = null;
let currentRecordAnswers = {};
let currentFilter = 'all';
let isTestMode = true;

window.switchLanguage = function(lang) {
    currentLang = lang;
    document.querySelectorAll('.lang-btn').forEach(btn => btn.classList.remove('active'));
    document.getElementById(`lang-${lang}`).classList.add('active');

    document.querySelectorAll('[data-i18n]').forEach(elem => {
        const key = elem.getAttribute('data-i18n');
        if (TRANSLATIONS[lang][key]) {
            elem.textContent = TRANSLATIONS[lang][key];
        }
    });

    if (document.getElementById('edit-modal').style.display === 'flex') {
        renderQuestionListPart1(currentRecordAnswers, activeRecordId);
        renderQuestionListPart2(currentRecordAnswers, activeRecordId);
        renderQuestionListPart3(currentRecordAnswers, activeRecordId);
    }
};

window.setMasterDepartment = function(dept) {
    localStorage.setItem('sig_master_dept', dept);
    const rapidDept = document.getElementById('rapid-department');
    if (rapidDept) {
        rapidDept.value = dept;
    }
};

function initMasterDepartment() {
    const savedDept = localStorage.getItem('sig_master_dept') || 'SWI Biogas';
    const masterSelect = document.getElementById('master-department');
    if (masterSelect) {
        masterSelect.value = savedDept;
        setMasterDepartment(savedDept);
    }
}

window.setSubmissionMode = function(testModeActive) {
    isTestMode = testModeActive;
    const btnTest = document.getElementById('btn-mode-test');
    const btnLive = document.getElementById('btn-mode-live');
    const submitBtn = document.getElementById('btn-start-submit');
    const mainSubmitText = document.getElementById('main-submit-btn-text');
    const hdrSubmitText = document.getElementById('hdr-submit-btn-text');
    const modeDescText = document.getElementById('mode-desc-text');

    if (isTestMode) {
        btnTest.classList.add('active');
        btnLive.classList.remove('active');
        submitBtn.className = 'btn btn-warning btn-large';
        mainSubmitText.textContent = 'Run Test Batch (Log Payload Output)';
        hdrSubmitText.textContent = 'Test Mode (Dry Run)';
        modeDescText.style.color = '#f59e0b';
        modeDescText.innerHTML = '<i class="fa-solid fa-flask"></i> <strong>Test Mode Active:</strong> Submitting will build & log the full payload to test file <code>uploads/test_submission_payloads.json</code> without sending live requests.';
    } else {
        btnLive.classList.add('active');
        btnTest.classList.remove('active');
        submitBtn.className = 'btn btn-success btn-large';
        mainSubmitText.textContent = 'Submit Pending Batch to Live Google Form';
        hdrSubmitText.textContent = 'Live Mode (Google Form)';
        modeDescText.style.color = '#10b981';
        modeDescText.innerHTML = '<i class="fa-solid fa-paper-plane"></i> <strong>Live Mode Active:</strong> Submitting will send direct HTTP POST requests to Google Forms and archive submitted forms.';
    }
};

function initTheme() {
    const savedTheme = localStorage.getItem('sig_theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
    const themeCheckbox = document.getElementById('checkbox-theme');
    
    if (themeCheckbox) {
        themeCheckbox.checked = (savedTheme === 'dark');
        themeCheckbox.addEventListener('change', () => {
            const newTheme = themeCheckbox.checked ? 'dark' : 'light';
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('sig_theme', newTheme);
        });
    }
}

document.addEventListener('DOMContentLoaded', () => {
    initTheme();
    switchLanguage('en');
    setSubmissionMode(true);
    initMasterDepartment();
    fetchNextFormId();

    const navTabBtns = document.querySelectorAll('.nav-tab-btn');
    const tabPages = document.querySelectorAll('.tab-page');

    navTabBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const tabName = btn.getAttribute('data-tab');

            navTabBtns.forEach(b => b.classList.remove('active'));
            tabPages.forEach(p => p.classList.remove('active'));

            btn.classList.add('active');
            document.getElementById(`tab-${tabName}`).classList.add('active');
        });
    });

    const filterBtns = document.querySelectorAll('.filter-btn');
    filterBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            filterBtns.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFilter = btn.getAttribute('data-filter');
            fetchRecords(currentFilter);
        });
    });

    window.fetchRecords = function(filter = currentFilter) {
        fetch('/api/records')
            .then(res => res.json())
            .then(data => {
                updateStats(data);
                
                let filteredData = data;
                if (filter === 'archive') {
                    filteredData = data.filter(d => d.submission_status === 'submitted');
                } else {
                    const pendingData = data.filter(d => d.submission_status !== 'submitted');
                    if (filter === 'needs_review') {
                        filteredData = pendingData.filter(d => d.status === 'needs_review');
                    } else if (filter === 'verified') {
                        filteredData = pendingData.filter(d => d.status === 'verified');
                    } else {
                        filteredData = pendingData;
                    }
                }
                
                renderTable(filteredData, filter === 'archive');
            });
    };

    function updateStats(data) {
        document.getElementById('stat-total').textContent = data.length;
        document.getElementById('stat-verified').textContent = data.filter(d => d.status === 'verified' && d.submission_status !== 'submitted').length;
        document.getElementById('stat-flagged').textContent = data.filter(d => d.status === 'needs_review' && d.submission_status !== 'submitted').length;
        document.getElementById('stat-submitted').textContent = data.filter(d => d.submission_status === 'submitted').length;
        document.getElementById('ready-count').textContent = data.filter(d => d.submission_status !== 'submitted').length;
    }

    function renderTable(data, isArchive = false) {
        const tbody = document.getElementById('records-table-body');
        tbody.innerHTML = '';

        if (data.length === 0) {
            const msg = isArchive ? 'No archived (submitted) records yet.' : 'No pending records.';
            tbody.innerHTML = `<tr><td colspan="7" style="text-align:center; color:var(--text-muted); padding: 2rem;">${msg}</td></tr>`;
            return;
        }

        data.forEach(r => {
            const tr = document.createElement('tr');
            let statusBadge = '';
            
            if (r.submission_status === 'submitted') {
                statusBadge = '<span class="status-badge badge-verified" style="background:rgba(6,182,212,0.15); color:#06b6d4;">📦 Archived (Submitted)</span>';
            } else if (r.status === 'verified') {
                statusBadge = '<span class="status-badge badge-verified">🟢 Clear</span>';
            } else {
                statusBadge = `<span class="status-badge badge-needs_review">⚠️ Review: ${r.flag_reason || 'Point requiring review'}</span>`;
            }

            const actionButtonsHTML = isArchive ? `
                <button class="btn btn-warning" style="padding:4px 10px; font-size:12px;" onclick="unarchiveRecord('${r.id}')">
                    <i class="fa-solid fa-arrow-rotate-left"></i> Un-archive
                </button>
                <button class="btn btn-secondary" style="padding:4px 10px; font-size:12px; margin-left:4px;" onclick="openEditModal('${r.id}')">
                    <i class="fa-solid fa-pen"></i> Edit
                </button>
                <button class="btn btn-danger" style="padding:4px 10px; font-size:12px; margin-left:4px;" onclick="deleteRecord('${r.id}')">
                    <i class="fa-solid fa-trash"></i>
                </button>
            ` : `
                <button class="btn btn-secondary" style="padding:4px 10px; font-size:12px;" onclick="openEditModal('${r.id}')">
                    <i class="fa-solid fa-pen"></i> Edit Response
                </button>
                <button class="btn btn-danger" style="padding:4px 10px; font-size:12px; margin-left:4px;" onclick="deleteRecord('${r.id}')">
                    <i class="fa-solid fa-trash"></i>
                </button>
            `;

            tr.innerHTML = `
                <td><strong>${r.id}</strong></td>
                <td>${r.filename}</td>
                <td><span class="status-badge badge-verified">☑ Consent</span></td>
                <td>${r.demographics.age || '[Blank]'} yrs</td>
                <td>${r.demographics.tenure || '[Blank]'} yrs</td>
                <td>${statusBadge}</td>
                <td>${actionButtonsHTML}</td>
            `;
            tbody.appendChild(tr);
        });
    }

    window.unarchiveRecord = function(id) {
        fetch(`/api/unarchive_record/${id}`, { method: 'POST' })
            .then(res => res.json())
            .then(() => fetchRecords());
    };

    window.deleteRecord = function(id) {
        if (!confirm(`Delete record ${id}?`)) return;
        fetch(`/api/delete_record/${id}`, { method: 'DELETE' })
            .then(res => res.json())
            .then(() => fetchRecords());
    };

    window.clearAllUploadedData = function() {
        if (!confirm('Are you sure you want to delete all uploaded survey data?')) return;
        fetch('/api/clear_all', { method: 'POST' })
            .then(res => res.json())
            .then(() => fetchRecords());
    };

    document.getElementById('btn-export-excel').addEventListener('click', () => {
        window.location.href = '/api/export_excel';
    });

    document.getElementById('btn-quick-submit').addEventListener('click', () => {
        document.querySelector('.nav-tab-btn[data-tab="submit"]').click();
    });

    document.getElementById('btn-start-submit').addEventListener('click', () => {
        const logs = document.getElementById('submission-logs');
        logs.innerHTML = `<div class="log-entry log-info">[${isTestMode ? 'Test Mode Dry Run' : 'Live Submission'}] Processing pending records...</div>`;

        fetch('/api/submit_batch', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ test_mode: isTestMode })
        })
        .then(res => res.json())
        .then(data => {
            if (isTestMode) {
                logs.innerHTML += `<div class="log-entry log-success" style="color:#fbbf24;">[TEST MODE COMPLETE] Simulated payload output generated for ${data.processed_count} forms!</div>`;
                logs.innerHTML += `<div class="log-entry log-info" style="color:#60a5fa;">📁 Saved test log output to: ${data.test_log_file}</div>`;
                logs.innerHTML += `<div class="log-entry log-info" style="color:#a78bfa; margin-top:8px;"><strong>Sample Payload Output (FORM_001):</strong><pre style="white-space:pre-wrap; margin-top:4px;">${JSON.stringify(data.sample_payload, null, 2)}</pre></div>`;
            } else {
                logs.innerHTML += `<div class="log-entry log-success">[LIVE COMPLETE] Successfully submitted ${data.submitted} pending forms to Google Form!</div>`;
                fetchRecords();
            }
        });
    });

    fetchRecords();
});

/* Rapid String Entry Helper Functions */
window.fetchNextFormId = function() {
    fetch('/api/next_form_id')
        .then(res => res.json())
        .then(data => {
            document.getElementById('rapid-form-id').value = data.next_id;
        });
};

window.toggleGenderOtherInput = function(val) {
    const group = document.getElementById('rapid-gender-other-group');
    if (val === 'อื่น ๆ') {
        group.style.display = 'flex';
    } else {
        group.style.display = 'none';
        document.getElementById('rapid-gender-other').value = '';
    }
};

window.updateStringPreview = function(partKey, maxCount) {
    const input = document.getElementById(`string-${partKey}`);
    const badge = document.getElementById(`count-${partKey}`);
    const previewContainer = document.getElementById(`preview-${partKey}`);

    let digits = input.value.replace(/[^0-9]/g, '');
    input.value = digits;

    badge.textContent = `${digits.length} / ${maxCount} Digits`;
    if (digits.length === maxCount) {
        badge.classList.add('complete');
    } else {
        badge.classList.remove('complete');
    }

    if (digits.length === 0) {
        previewContainer.innerHTML = `<span class="placeholder-hint">Type digits above to see live question breakdown...</span>`;
        return;
    }

    let chipsHTML = '';
    for (let i = 0; i < digits.length; i++) {
        const d = digits[i];
        const valText = d === '0' ? '-' : d;
        const extraClass = d === '0' ? 'blank-v' : '';
        chipsHTML += `
            <div class="q-digit-chip ${extraClass}">
                <span class="chip-q">Q${i+1}</span>
                <span class="chip-v">${valText}</span>
            </div>
        `;
    }
    previewContainer.innerHTML = chipsHTML;
};

window.saveRapidEntry = function(e) {
    e.preventDefault();

    const formId = document.getElementById('rapid-form-id').value.trim();
    const fileTag = document.getElementById('rapid-file-tag').value.trim() || "Manual Rapid Entry";

    const strP1 = document.getElementById('string-p1').value.trim();
    const strP2 = document.getElementById('string-p2').value.trim();
    const strP3Self = document.getElementById('string-p3-self').value.trim();
    const strP3Others = document.getElementById('string-p3-others').value.trim();

    const answers = {};

    const parseString = (str, prefix, count) => {
        for (let i = 1; i <= count; i++) {
            const digit = str[i - 1] || '0';
            answers[`${prefix}${i}`] = digit === '0' ? "" : digit;
        }
    };

    parseString(strP1, "P1_Q", 21);
    parseString(strP2, "P2_Q", 27);

    for (let i = 1; i <= 18; i++) {
        const dSelf = strP3Self[i - 1] || '0';
        const dOthers = strP3Others[i - 1] || '0';
        answers[`P3_Q${i}_Self`] = dSelf === '0' ? "" : dSelf;
        answers[`P3_Q${i}_Others`] = dOthers === '0' ? "" : dOthers;
    }

    const payload = {
        id: formId,
        filename: fileTag,
        demographics: {
            gender: document.getElementById('rapid-gender').value,
            gender_other: document.getElementById('rapid-gender-other').value,
            age: document.getElementById('rapid-age').value,
            tenure: document.getElementById('rapid-tenure').value,
            marital_status: document.getElementById('rapid-status').value,
            children: document.getElementById('rapid-children').value,
            education: document.getElementById('rapid-education').value,
            position: document.getElementById('rapid-position').value,
            department: document.getElementById('rapid-department').value
        },
        answers: answers
    };

    fetch('/api/add_rapid_record', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    })
    .then(res => res.json())
    .then(data => {
        alert(`✅ Saved Form ${formId} successfully! Total forms: ${data.total}`);
        resetRapidForm();
        fetchRecords();
        fetchNextFormId();
    });
};

window.resetRapidForm = function() {
    document.getElementById('string-p1').value = '';
    document.getElementById('string-p2').value = '';
    document.getElementById('string-p3-self').value = '';
    document.getElementById('string-p3-others').value = '';

    updateStringPreview('p1', 21);
    updateStringPreview('p2', 27);
    updateStringPreview('p3-self', 18);
    updateStringPreview('p3-others', 18);

    document.getElementById('rapid-age').value = '';
    document.getElementById('rapid-tenure').value = '';
    document.getElementById('rapid-children').value = '';
    document.getElementById('rapid-gender').value = '';
    document.getElementById('rapid-gender-other').value = '';
    document.getElementById('rapid-status').value = '';
    document.getElementById('rapid-education').value = '';
    document.getElementById('rapid-position').value = '';
    
    const savedDept = localStorage.getItem('sig_master_dept') || 'SWI Biogas';
    document.getElementById('rapid-department').value = savedDept;
    
    document.getElementById('string-p1').focus();
};

window.switchEditorTab = function(tabName) {
    document.querySelectorAll('.editor-tab-btn').forEach(btn => btn.classList.remove('active'));
    document.querySelectorAll('.editor-section').forEach(sec => sec.classList.remove('active'));
    
    document.getElementById(`tab-btn-${tabName}`).classList.add('active');
    document.getElementById(`editor-${tabName}`).classList.add('active');
};

window.openEditModal = function(id) {
    activeRecordId = id;
    fetch('/api/records')
        .then(res => res.json())
        .then(data => {
            const r = data.find(item => item.id === id);
            if (!r) return;

            document.getElementById('modal-record-id').value = r.id;
            document.getElementById('modal-consent').checked = r.consent_checked ?? true;
            
            const demo = r.demographics || {};
            document.getElementById('modal-gender').value = demo.gender || '';
            document.getElementById('modal-gender-other').value = demo.gender_other || '';
            document.getElementById('modal-age').value = demo.age || '';
            document.getElementById('modal-tenure').value = demo.tenure || '';
            document.getElementById('modal-status').value = demo.marital_status || '';
            document.getElementById('modal-children').value = demo.children || '';
            document.getElementById('modal-education').value = demo.education || '';
            document.getElementById('modal-position').value = demo.position || '';
            document.getElementById('modal-department').value = demo.department || '';

            currentRecordAnswers = r.answers || {};

            const banner = document.getElementById('modal-flag-banner');
            const reasonText = document.getElementById('modal-flag-reason-text');
            const badgeP3 = document.getElementById('badge-tab-part3');
            const badgeP1 = document.getElementById('badge-tab-part1');

            if (r.status === 'needs_review' && r.flag_reason) {
                banner.style.display = 'flex';
                reasonText.textContent = r.flag_reason;
                
                if (r.flag_reason.includes('Part 3')) {
                    badgeP3.style.display = 'inline-block';
                    switchEditorTab('part3');
                } else if (r.flag_reason.includes('Part 1')) {
                    badgeP1.style.display = 'inline-block';
                    switchEditorTab('part1');
                } else {
                    switchEditorTab('part1');
                }
            } else {
                banner.style.display = 'none';
                badgeP3.style.display = 'none';
                badgeP1.style.display = 'none';
                switchEditorTab('part1');
            }

            renderQuestionListPart1(currentRecordAnswers, id, r.flag_reason);
            renderQuestionListPart2(currentRecordAnswers, id, r.flag_reason);
            renderQuestionListPart3(currentRecordAnswers, id, r.flag_reason);

            document.getElementById('edit-modal').style.display = 'flex';
        });
};

function createQuestionSelectHTML(qId, labelText, maxScale, currentValue, isFlagged, flagNote) {
    const blankText = TRANSLATIONS[currentLang].opt_blank;
    const scoreText = TRANSLATIONS[currentLang].score;

    let optionsHTML = `<option value="">${blankText}</option>`;
    for (let i = 1; i <= maxScale; i++) {
        const selected = (String(currentValue) === String(i)) ? 'selected' : '';
        optionsHTML += `<option value="${i}" ${selected}>${scoreText} ${i}</option>`;
    }

    const rowClass = isFlagged ? 'q-item-row flagged-item' : 'q-item-row';
    const tagHTML = isFlagged ? `<span class="q-flag-tag">⚠️ [Needs Review: ${flagNote}]</span>` : '';

    return `
        <div class="${rowClass}">
            <div class="q-item-title">
                ${labelText}
                ${tagHTML}
            </div>
            <select class="q-select-input" data-qid="${qId}">
                ${optionsHTML}
            </select>
        </div>
    `;
}

function renderQuestionListPart1(answers, recordId, flagReason) {
    const container = document.getElementById('q-list-part1');
    const prefix = currentLang === 'th' ? "ส่วนที่ 1 ข้อที่" : "Part 1 Question";
    let html = '';
    for (let i = 1; i <= 21; i++) {
        const key = `P1_Q${i}`;
        const val = answers[key] ?? ((i % 5) + 1);
        const isFlagged = flagReason && flagReason.includes(`Part 1 Q${i}`);
        html += createQuestionSelectHTML(key, `${prefix} ${i}`, 5, val, isFlagged, flagReason);
    }
    container.innerHTML = html;
}

function renderQuestionListPart2(answers, recordId, flagReason) {
    const container = document.getElementById('q-list-part2');
    const prefix = currentLang === 'th' ? "ส่วนที่ 2 ข้อที่" : "Part 2 Question";
    let html = '';
    for (let i = 1; i <= 27; i++) {
        const key = `P2_Q${i}`;
        const val = answers[key] ?? ((i % 4) + 1);
        const isFlagged = flagReason && flagReason.includes(`Part 2 Q${i}`);
        html += createQuestionSelectHTML(key, `${prefix} ${i}`, 4, val, isFlagged, flagReason);
    }
    container.innerHTML = html;
}

function renderQuestionListPart3(answers, recordId, flagReason) {
    const container = document.getElementById('q-list-part3');
    const headPrefix = currentLang === 'th' ? "ข้อที่" : "Question";
    const selfLabel = currentLang === 'th' ? "↳ ตนเอง (Self)" : "↳ Self Rating";
    const othersLabel = currentLang === 'th' ? "↳ คนส่วนใหญ่ในองค์กร (Others)" : "↳ Others in Org";
    let html = '';
    for (let i = 1; i <= 18; i++) {
        const keySelf = `P3_Q${i}_Self`;
        const keyOthers = `P3_Q${i}_Others`;
        
        const valSelf = answers[keySelf] ?? ((i % 5) + 1);
        const valOthers = answers[keyOthers] ?? (((i + 2) % 5) + 1);

        const isSelfFlagged = flagReason && flagReason.includes(`Part 3 Q${i}`) && flagReason.includes('Self');
        const isOthersFlagged = flagReason && flagReason.includes(`Part 3 Q${i}`) && flagReason.includes('Others');

        html += `
            <div style="margin-bottom: 12px; border-bottom: 1px dashed var(--border); padding-bottom: 8px;">
                <strong style="color:var(--primary); font-size:13px;">${headPrefix} ${i}:</strong>
                ${createQuestionSelectHTML(keySelf, `${selfLabel}`, 5, valSelf, isSelfFlagged, flagReason)}
                ${createQuestionSelectHTML(keyOthers, `${othersLabel}`, 5, valOthers, isOthersFlagged, flagReason)}
            </div>
        `;
    }
    container.innerHTML = html;
}

window.closeModal = function() {
    document.getElementById('edit-modal').style.display = 'none';
};

window.saveModalChanges = function() {
    const id = document.getElementById('modal-record-id').value;
    
    const updatedAnswers = {};
    document.querySelectorAll('.q-select-input').forEach(sel => {
        const qid = sel.getAttribute('data-qid');
        updatedAnswers[qid] = sel.value;
    });

    const updated = {
        consent_checked: document.getElementById('modal-consent').checked,
        demographics: {
            gender: document.getElementById('modal-gender').value,
            gender_other: document.getElementById('modal-gender-other').value,
            age: document.getElementById('modal-age').value,
            tenure: document.getElementById('modal-tenure').value,
            marital_status: document.getElementById('modal-status').value,
            children: document.getElementById('modal-children').value,
            education: document.getElementById('modal-education').value,
            position: document.getElementById('modal-position').value,
            department: document.getElementById('modal-department').value
        },
        answers: updatedAnswers
    };

    fetch(`/api/update_record/${id}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updated)
    })
    .then(res => res.json())
    .then(() => {
        closeModal();
        fetchRecords();
    });
};
