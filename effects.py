import cv2
import numpy as np
import os


# carica il classificatore haar per le facce
_face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
_eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

# frame precedente per ghost effect e motion detection
_prev_frame = None


def detect_faces(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = _face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
    return faces if len(faces) > 0 else []


# sfondo sfocato tranne le facce rilevate
def apply_blur_background(frame):
    copy = frame.copy()
    faces = detect_faces(copy)
    blurred = cv2.GaussianBlur(copy, (31, 31), 0)
    for (x, y, w, h) in faces:
        pad = 20
        x1 = max(0, x - pad)
        y1 = max(0, y - pad)
        x2 = min(copy.shape[1], x + w + pad)
        y2 = min(copy.shape[0], y + h + pad)
        blurred[y1:y2, x1:x2] = copy[y1:y2, x1:x2]
    return blurred


# sovrappone un PNG con canale alpha su una zona del frame
def _overlay_png(frame, img_path, x, y, w, h):
    if not os.path.exists(img_path):
        return frame
    overlay = cv2.imread(img_path, cv2.IMREAD_UNCHANGED)
    if overlay is None or overlay.shape[2] < 4:
        return frame
    overlay = cv2.resize(overlay, (w, h))
    alpha = overlay[:, :, 3] / 255.0
    for c in range(3):
        frame[y:y+h, x:x+w, c] = (
            alpha * overlay[:, :, c] + (1 - alpha) * frame[y:y+h, x:x+w, c]
        ).astype(np.uint8)
    return frame


# cappello posizionato sopra la faccia
def apply_hat(frame, assets_dir="assets"):
    copy = frame.copy()
    faces = detect_faces(copy)
    hat_path = os.path.join(assets_dir, "cappello.png")
    for (x, y, w, h) in faces:
        hat_h = int(h * 0.6)
        hat_y = max(0, y - hat_h)
        if hat_y + hat_h > 0 and x + w <= copy.shape[1]:
            copy = _overlay_png(copy, hat_path, x, hat_y, w, hat_h)
    return copy


# occhiali posizionati all'altezza degli occhi
def apply_glasses(frame, assets_dir="assets"):
    copy = frame.copy()
    gray = cv2.cvtColor(copy, cv2.COLOR_BGR2GRAY)
    faces = detect_faces(copy)
    glasses_path = os.path.join(assets_dir, "occhiali.png")
    for (fx, fy, fw, fh) in faces:
        roi = gray[fy:fy+fh, fx:fx+fw]
        eyes = _eye_cascade.detectMultiScale(roi, scaleFactor=1.1, minNeighbors=5)
        if len(eyes) >= 1:
            ex, ey, ew, eh = sorted(eyes, key=lambda e: e[1])[0]
            gx = fx
            gy = fy + ey - eh // 4
            gw = fw
            gh = int(fh * 0.25)
            if gy + gh <= copy.shape[0] and gx + gw <= copy.shape[1]:
                copy = _overlay_png(copy, glasses_path, gx, gy, gw, gh)
    return copy


# etichetta nome sopra ogni faccia rilevata
def apply_label(frame, label="Studente"):
    copy = frame.copy()
    faces = detect_faces(copy)
    for (x, y, w, h) in faces:
        cv2.putText(copy, label, (x, max(0, y - 10)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 100), 2)
    return copy


# ghost effect: mix del frame corrente con il precedente
def apply_ghost(frame, alpha=0.6):
    global _prev_frame
    copy = frame.copy()
    if _prev_frame is not None and _prev_frame.shape == copy.shape:
        result = cv2.addWeighted(copy, alpha, _prev_frame, 1 - alpha, 0)
    else:
        result = copy
    _prev_frame = copy.copy()
    return result


# motion detection: evidenzia zone in movimento
def apply_motion_detection(frame, threshold=25):
    global _prev_frame
    copy = frame.copy()
    if _prev_frame is not None and _prev_frame.shape == copy.shape:
        diff = cv2.absdiff(copy, _prev_frame)
        gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        _, mask = cv2.threshold(gray_diff, threshold, 255, cv2.THRESH_BINARY)
        mask_bgr = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)
        highlight = np.zeros_like(copy)
        highlight[:, :, 2] = mask  # rosso nelle zone di movimento
        copy = cv2.addWeighted(copy, 1.0, highlight, 0.6, 0)
    _prev_frame = frame.copy()
    return copy


# motion blur simulato con kernel direzionale
def apply_motion_blur(frame, size=20):
    copy = frame.copy()
    kernel = np.zeros((size, size))
    kernel[size // 2, :] = 1.0 / size
    return cv2.filter2D(copy, -1, kernel)


# resetta il frame precedente (utile al cambio effetto)
def reset_prev_frame():
    global _prev_frame
    _prev_frame = None
