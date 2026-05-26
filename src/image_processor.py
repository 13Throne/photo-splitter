# ================================================
# src/image_processor.py - Clean Version
# ================================================

import cv2
import numpy as np
import os

def split_scan(image_path, output_folder):
    """
    High-quality photo splitter for family archives
    """
    try:
        img = cv2.imread(image_path)
        if img is None:
            print(f"❌ Could not load: {image_path}")
            return

        base_name = os.path.splitext(os.path.basename(image_path))[0]
        h, w = img.shape[:2]
        
        print(f"📸 Processing: {base_name} ({w}x{h})")

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        thresh = cv2.adaptiveThreshold(blurred, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                       cv2.THRESH_BINARY_INV, 11, 2)

        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7))
        cleaned = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)
        cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_OPEN, kernel, iterations=1)

        contours, _ = cv2.findContours(cleaned, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        print(f"   Found {len(contours)} potential objects")

        valid_contours = []
        min_area = (h * w) * 0.003
        max_area = (h * w) * 0.92
        
        for contour in contours:
            area = cv2.contourArea(contour)
            x, y, cw, ch = cv2.boundingRect(contour)
            
            if area < min_area or area > max_area:
                continue
            if cw > w * 0.96 or ch > h * 0.96:
                continue
            if cw < 60 or ch < 60:
                continue
            
            aspect = cw / (ch + 1e-5)
            if aspect < 0.25 or aspect > 4.0:
                continue
            
            valid_contours.append((contour, area, x, y, cw, ch))
        
        valid_contours.sort(key=lambda x: x[1], reverse=True)
        
        final_contours = []
        for contour, area, x, y, cw, ch in valid_contours:
            is_nested = False
            for _, _, ox, oy, ocw, och in final_contours:
                overlap_x = min(x + cw, ox + ocw) - max(x, ox)
                overlap_y = min(y + ch, oy + och) - max(y, oy)
                if overlap_x > 0 and overlap_y > 0:
                    overlap_area = overlap_x * overlap_y
                    if overlap_area > (cw * ch) * 0.4:
                        is_nested = True
                        break
            if not is_nested:
                final_contours.append((contour, area, x, y, cw, ch))

        print(f"   Filtered to {len(final_contours)} images")

        count = 0
        for contour, area, x, y, cw, ch in final_contours:
            padding = int(max(cw, ch) * 0.18)
            padding = max(50, min(160, padding))
            
            x1 = max(0, x - padding)
            y1 = max(0, y - padding)
            x2 = min(w, x + cw + padding)
            y2 = min(h, y + ch + padding)
            
            photo = img[y1:y2, x1:x2]
            
            output_path = os.path.join(output_folder, f"{base_name}_{count+1:03d}.png")
            cv2.imwrite(output_path, photo, [cv2.IMWRITE_PNG_COMPRESSION, 2])
            
            print(f"   ✅ Saved: {os.path.basename(output_path)}  ({photo.shape[1]}x{photo.shape[0]})")
            count += 1

        if count == 0:
            print(f"   ⚠️ No images detected.")

        print(f"   Finished: {count} photos extracted\n")

    except Exception as e:
        print(f"❌ Error: {e}")