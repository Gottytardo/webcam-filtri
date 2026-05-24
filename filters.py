import cv2
import numpy as np


# converte il frame in scala di grigi (3 canali per compatibilità)
def apply_grayscale(frame):
    copy = frame.copy()
    gray = cv2.cvtColor(copy, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


# inverte tutti i valori dei pixel
def apply_negative(frame):
    copy = frame.copy()
    return cv2.bitwise_not(copy)


# tono caldo seppia tramite trasformazione lineare sui canali
def apply_sepia(frame):
    copy = frame.copy().astype(np.float64)
    b = copy[:, :, 0] * 0.272 + copy[:, :, 1] * 0.534 + copy[:, :, 2] * 0.131
    g = copy[:, :, 0] * 0.349 + copy[:, :, 1] * 0.686 + copy[:, :, 2] * 0.168
    r = copy[:, :, 0] * 0.393 + copy[:, :, 1] * 0.769 + copy[:, :, 2] * 0.189
    result = np.stack([
        np.clip(b, 0, 255),
        np.clip(g, 0, 255),
        np.clip(r, 0, 255)
    ], axis=2).astype(np.uint8)
    return result


# mappa termica con colormap JET su scala di grigi
def apply_heatmap(frame):
    copy = frame.copy()
    gray = cv2.cvtColor(copy, cv2.COLOR_BGR2GRAY)
    return cv2.applyColorMap(gray, cv2.COLORMAP_JET)


# effetto cartoon: bilateral filter + bordi canny neri sovrapposti
def apply_cartoon(frame):
    copy = frame.copy()
    for _ in range(4):
        copy = cv2.bilateralFilter(copy, 9, 75, 75)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 80, 160)
    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    mask = edges_bgr > 0
    copy[mask] = 0
    return copy


# pixelate: riduce risoluzione e riscala con nearest neighbor
def apply_pixelate(frame, block=16):
    copy = frame.copy()
    h, w = copy.shape[:2]
    small = cv2.resize(copy, (w // block, h // block), interpolation=cv2.INTER_LINEAR)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_NEAREST)


# vignettatura: bordi scuri con maschera gaussiana
def apply_vignette(frame):
    copy = frame.copy()
    h, w = copy.shape[:2]
    X = cv2.getGaussianKernel(w, w * 0.5)
    Y = cv2.getGaussianKernel(h, h * 0.5)
    mask = Y * X.T
    mask = mask / mask.max()
    for i in range(3):
        copy[:, :, i] = (copy[:, :, i] * mask).astype(np.uint8)
    return copy


# specchio orizzontale
def apply_mirror(frame):
    return cv2.flip(frame.copy(), 1)


# solarizzazione: inverte i pixel sopra una certa soglia
def apply_solarize(frame, threshold=128):
    copy = frame.copy()
    mask = copy >= threshold
    copy[mask] = 255 - copy[mask]
    return copy
