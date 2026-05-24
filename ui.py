import cv2
import numpy as np


# disegna il pannello HUD in alto a sinistra
def draw_hud(frame, filter_name, face_count, fps, recording=False):
    overlay = frame.copy()
    cv2.rectangle(overlay, (8, 8), (300, 90), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.45, frame, 0.55, 0, frame)

    cv2.putText(frame, f"Filtro: {filter_name}", (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 255, 180), 2)
    cv2.putText(frame, f"Facce: {face_count}", (15, 55),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 200, 255), 2)
    cv2.putText(frame, f"FPS: {fps:.1f}", (15, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (200, 200, 200), 2)

    if recording:
        cv2.circle(frame, (frame.shape[1] - 25, 25), 10, (0, 0, 220), -1)
        cv2.putText(frame, "REC", (frame.shape[1] - 70, 32),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 220), 2)


# disegna la barra filtri in basso con quello attivo evidenziato
def draw_filter_bar(frame, filters_list, active_index):
    h, w = frame.shape[:2]
    bar_h = 36
    bar_y = h - bar_h
    n = len(filters_list)
    slot_w = w // n

    overlay = frame.copy()
    cv2.rectangle(overlay, (0, bar_y), (w, h), (10, 10, 10), -1)
    cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)

    for i, name in enumerate(filters_list):
        x = i * slot_w
        if i == active_index:
            cv2.rectangle(frame, (x + 2, bar_y + 2), (x + slot_w - 2, h - 2), (0, 200, 120), -1)
            color = (0, 0, 0)
        else:
            color = (180, 180, 180)
        short = name[:8] if len(name) > 8 else name
        cv2.putText(frame, short, (x + 5, h - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.42, color, 1)


# pannello tasti compatto in alto a destra
def draw_keys(frame):
    h, w = frame.shape[:2]
    tasti = [
        "F/f  filtro +/-",
        "V/v  effetto +/-",
        "S    screenshot",
        "R    rec on/off",
        "A    auto mode",
        "Q    esci",
    ]
    font = cv2.FONT_HERSHEY_SIMPLEX
    scale = 0.38
    pad = 6
    line_h = 16
    box_w = 148
    box_h = len(tasti) * line_h + pad * 2
    x0 = w - box_w - 10
    y0 = 8

    overlay = frame.copy()
    cv2.rectangle(overlay, (x0, y0), (x0 + box_w, y0 + box_h), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.45, frame, 0.55, 0, frame)

    for i, riga in enumerate(tasti):
        cv2.putText(frame, riga, (x0 + pad, y0 + pad + line_h * (i + 1) - 3),
                    font, scale, (200, 200, 200), 1)


# mostra messaggio temporaneo al centro del frame
def draw_message(frame, text, color=(255, 255, 255)):
    h, w = frame.shape[:2]
    size = cv2.getTextSize(text, cv2.FONT_HERSHEY_SIMPLEX, 0.9, 2)[0]
    x = (w - size[0]) // 2
    y = h // 2
    cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 4)
    cv2.putText(frame, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)