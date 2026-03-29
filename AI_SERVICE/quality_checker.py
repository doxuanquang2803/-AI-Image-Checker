# quality_checker.py
import cv2
import numpy as np
from PIL import Image
import io

def check_image_quality(image_bytes: bytes):
    warnings = []

    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    img_np = np.array(image)

    gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)

    # 1. Blur detection (Laplacian)
    blur_score = cv2.Laplacian(gray, cv2.CV_64F).var()
    if blur_score < 100:
        warnings.append("Hinh anh co the bi mo")

    # 2. Brightness check
    brightness = np.mean(gray)
    if brightness < 50:
        warnings.append("Hinh anh qua toi")
    elif brightness > 220:
        warnings.append("Hinh anh qua sang")

    # 3. Contrast check
    contrast = gray.std()
    if contrast < 30:
        warnings.append("Do tuong phan thap, chu the khong ro")

    if not warnings:
        warnings.append("Chat luong hinh anh tot")

    return warnings
