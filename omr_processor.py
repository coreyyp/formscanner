import cv2
import numpy as np
import os
import json

try:
    import fitz  # PyMuPDF for handling multi-page PDFs
except ImportError:
    fitz = None

THAI_TO_ARABIC_DIGITS = {
    '๐': '0', '๑': '1', '๒': '2', '๓': '3', '๔': '4',
    '๕': '5', '๖': '6', '๗': '7', '๘': '8', '๙': '9'
}

def convert_thai_numerals_to_arabic(text_str):
    """
    Converts Thai numerals (๐ ๑ ๒ ๓ ๔ ๕ ๖ ๗ ๘ ๙) to standard Arabic digits (0 1 2 3 4 5 6 7 8 9).
    E.g. '๓๕ ปี' -> '35 ปี' -> '35'
    """
    if not text_str:
        return ""
    
    result = []
    for char in str(text_str):
        if char in THAI_TO_ARABIC_DIGITS:
            result.append(THAI_TO_ARABIC_DIGITS[char])
        else:
            result.append(char)
            
    res_str = "".join(result).strip()
    return res_str

def preprocess_image(image_input):
    if isinstance(image_input, str):
        img = cv2.imread(image_input)
        if img is None:
            raise ValueError(f"Could not read image at {image_input}")
    elif isinstance(image_input, np.ndarray):
        img = image_input
    else:
        raise ValueError("Invalid image input type")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    binary = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY_INV, 15, 5
    )
    return img, gray, binary

def get_ink_ratio(cell_binary):
    h, w = cell_binary.shape
    if h <= 4 or w <= 4:
        return 0.0
    
    pad_h, pad_w = int(h * 0.15), int(w * 0.15)
    inner = cell_binary[pad_h:h-pad_h, pad_w:w-pad_w]
    
    total_pixels = inner.shape[0] * inner.shape[1]
    if total_pixels == 0:
        return 0.0
        
    non_zero = cv2.countNonZero(inner)
    return non_zero / float(total_pixels)

def process_multipage_pdf_and_save_page_images(pdf_path, base_id_num, preview_dir):
    if not fitz:
        raise ImportError("PyMuPDF (fitz) is not installed.")

    doc = fitz.open(pdf_path)
    total_pages = doc.page_count
    records = []

    for page_idx in range(0, total_pages, 2):
        person_num = (page_idx // 2) + 1
        curr_id = f"FORM_{base_id_num + (person_num - 1):03d}"
        
        page_front = doc[page_idx]
        pix_front = page_front.get_pixmap(dpi=150)
        front_png_path = os.path.join(preview_dir, f"{curr_id}_front.png")
        pix_front.save(front_png_path)
        
        if page_idx + 1 < total_pages:
            page_back = doc[page_idx + 1]
            pix_back = page_back.get_pixmap(dpi=150)
            back_png_path = os.path.join(preview_dir, f"{curr_id}_back.png")
            pix_back.save(back_png_path)
            
        record = {
            "form_index": person_num,
            "record_id": curr_id,
            "page_front_num": page_idx + 1,
            "page_back_num": page_idx + 2 if page_idx + 1 < total_pages else None
        }
        records.append(record)

    doc.close()
    return records
