import cv2
import time
import datetime
import os

import filters
import effects
import ui

SCREENSHOT_DIR = "screenshots"
ASSETS_DIR = "assets"

FILTER_LIST = [
    ("Nessuno",     lambda f: f.copy()),
    ("Grigio",      filters.apply_grayscale),
    ("Negativo",    filters.apply_negative),
    ("Sepia",       filters.apply_sepia),
    ("Heatmap",     filters.apply_heatmap),
    ("Cartoon",     filters.apply_cartoon),
    ("Pixelate",    filters.apply_pixelate),
    ("Vignette",    filters.apply_vignette),
    ("Specchio",    filters.apply_mirror),
    ("Solarize",    filters.apply_solarize),
]

EFFECT_LIST = [
    ("Nessuno",         None),
    ("Blur BG",         effects.apply_blur_background),
    ("Ghost",           effects.apply_ghost),
    ("Motion Det.",     effects.apply_motion_detection),
    ("Motion Blur",     effects.apply_motion_blur),
    ("Cappello",        lambda f: effects.apply_hat(f, ASSETS_DIR)),
    ("Occhiali",        lambda f: effects.apply_glasses(f, ASSETS_DIR)),
    ("Label",           effects.apply_label),
]

os.makedirs(SCREENSHOT_DIR, exist_ok=True)


def main():
    print("Avvio...")
    cap = cv2.VideoCapture(0)
    print("Webcam aperta:", cap.isOpened())
    if not cap.isOpened():
        print("Errore: webcam non trovata.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    for _ in range(5):
        cap.read()

    filter_idx = 0
    effect_idx = 0
    recording = False
    auto_mode = False
    auto_interval = 3.0
    last_auto_switch = time.time()
    video_writer = None
    message_text = ""
    message_timer = 0.0
    prev_time = time.time()
    fps = 0.0

    print("Entro nel loop, premi Q per uscire")

    while True:
        ret, frame = cap.read()
        if not ret or frame is None:
            continue

        now = time.time()
        fps = 1.0 / max(now - prev_time, 0.001)
        prev_time = now

        if auto_mode and (now - last_auto_switch) >= auto_interval:
            filter_idx = (filter_idx + 1) % len(FILTER_LIST)
            effects.reset_prev_frame()
            last_auto_switch = now

        filter_name, filter_fn = FILTER_LIST[filter_idx]
        frame = filter_fn(frame)

        effect_name, effect_fn = EFFECT_LIST[effect_idx]
        if effect_fn is not None:
            frame = effect_fn(frame)

        face_count = len(effects.detect_faces(frame))
        active_name = filter_name if effect_name == "Nessuno" else f"{filter_name}+{effect_name}"

        ui.draw_hud(frame, active_name, face_count, fps, recording)
        ui.draw_keys(frame)

        filter_names = [name for name, _ in FILTER_LIST]
        ui.draw_filter_bar(frame, filter_names, filter_idx)

        if message_text and (time.time() - message_timer) < 1.5:
            ui.draw_message(frame, message_text)
        else:
            message_text = ""

        if auto_mode:
            cv2.putText(frame, "AUTO", (frame.shape[1] - 90, 60),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 220, 255), 2)

        if recording and video_writer is not None:
            video_writer.write(frame)

        cv2.imshow("Webcam Filtri", frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q') or key == ord('Q'):
            break

        elif key == ord('f'):
            filter_idx = (filter_idx + 1) % len(FILTER_LIST)
            effects.reset_prev_frame()

        elif key == ord('F'):
            filter_idx = (filter_idx - 1) % len(FILTER_LIST)
            effects.reset_prev_frame()

        elif key == ord('v'):
            effect_idx = (effect_idx + 1) % len(EFFECT_LIST)
            effects.reset_prev_frame()

        elif key == ord('V'):
            effect_idx = (effect_idx - 1) % len(EFFECT_LIST)
            effects.reset_prev_frame()

        elif key == ord('s') or key == ord('S'):
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(SCREENSHOT_DIR, f"screenshot_{ts}.jpg")
            cv2.imwrite(path, frame)
            message_text = f"Salvato: screenshot_{ts}.jpg"
            message_timer = time.time()

        elif key == ord('r') or key == ord('R'):
            if not recording:
                ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                out_path = os.path.join(SCREENSHOT_DIR, f"video_{ts}.mp4")
                h, w = frame.shape[:2]
                fourcc = cv2.VideoWriter_fourcc(*"mp4v")
                video_writer = cv2.VideoWriter(out_path, fourcc, 20.0, (w, h))
                recording = True
                message_text = "REC avviata"
                message_timer = time.time()
            else:
                recording = False
                if video_writer is not None:
                    video_writer.release()
                    video_writer = None
                message_text = "REC fermata"
                message_timer = time.time()

        elif key == ord('a') or key == ord('A'):
            auto_mode = not auto_mode
            last_auto_switch = time.time()
            message_text = "Auto ON" if auto_mode else "Auto OFF"
            message_timer = time.time()

    if video_writer is not None:
        video_writer.release()
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()