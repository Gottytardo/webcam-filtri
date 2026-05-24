# Webcam Filtri in Real Time

Applicazione desktop Python che accede alla webcam e permette di applicare filtri visivi, effetti speciali e overlay in tempo reale. Tutto controllato da tastiera mentre la webcam è attiva.

---

## Requisiti

- **Sistema operativo**: Windows, macOS, Linux, Raspberry Pi OS
- **Python**: 3.8 o superiore
- **Hardware**: webcam integrata o USB
- **Dipendenze**: opencv-python, numpy (installate automaticamente)

---

## Installazione

### Metodo 1 — Script automatico (Linux / macOS / Raspberry Pi)

```bash
git clone https://github.com/TUO_USERNAME/webcam-filtri.git
cd webcam-filtri
chmod +x run.sh
./run.sh
```

Lo script crea il virtualenv, installa tutto e avvia l'app da solo.

### Metodo 2 — Manuale (tutti i sistemi)

```bash
git clone https://github.com/TUO_USERNAME/webcam-filtri.git
cd webcam-filtri
pip install -r requirements.txt
python main.py
```

### Metodo 3 — PyCharm

1. Apri PyCharm → Open → seleziona la cartella del progetto
2. PyCharm rileva automaticamente il `requirements.txt` e propone di installare le dipendenze — clicca **Install**
3. Tasto destro su `main.py` → **Run 'main'**

---

## Come avviare

```bash
python main.py
```

oppure con lo script:

```bash
./run.sh
```

---

## Tasti disponibili

| Tasto | Azione |
|-------|--------|
| `Q` | Chiude l'app |
| `F` | Filtro successivo |
| `Shift+F` | Filtro precedente |
| `V` | Effetto successivo |
| `Shift+V` | Effetto precedente |
| `S` | Screenshot (salvato in `screenshots/`) |
| `R` | Avvia / ferma registrazione video |
| `A` | Attiva / disattiva modalità automatica |

---

## Filtri disponibili

| Nome | Descrizione |
|------|-------------|
| Nessuno | Frame originale |
| Grigio | Scala di grigi |
| Negativo | Inversione colori |
| Sepia | Tono caldo seppia |
| Heatmap | Mappa termica JET |
| Cartoon | Bilateral filter + bordi Canny |
| Pixelate | Effetto pixel art |
| Vignette | Bordi scuri sfumati |
| Specchio | Flip orizzontale |
| Solarize | Solarizzazione |

## Effetti disponibili

| Nome | Descrizione |
|------|-------------|
| Nessuno | Nessun effetto |
| Blur BG | Sfondo sfocato, faccia nitida |
| Ghost | Scia del frame precedente |
| Motion Det. | Evidenzia le zone in movimento |
| Motion Blur | Mosso direzionale simulato |
| Cappello | Overlay cappello sulla faccia |
| Occhiali | Overlay occhiali sugli occhi |
| Label | Etichetta testo sopra le facce |

---

## Note per Raspberry Pi

Su Raspberry Pi 4 l'app gira bene. Su Pi 3 si consiglia di disabilitare i filtri più pesanti (Cartoon, Motion Detection) perché l'elaborazione è più lenta.

Se la webcam non viene rilevata:
```bash
ls /dev/video*
```
Se l'indice non è 0, modifica questa riga in `main.py`:
```python
cap = cv2.VideoCapture(0)  # cambia 0 con l'indice corretto
```

Per installare opencv su Raspberry Pi OS se pip fallisce:
```bash
sudo apt-get install python3-opencv
```

---

## Struttura del progetto

```
webcam-filtri/
├── main.py          # Loop principale e gestione tasti
├── filters.py       # Filtri colore
├── effects.py       # Effetti con face detection
├── ui.py            # HUD e interfaccia a schermo
├── requirements.txt
├── run.sh
├── screenshots/     # Screenshot e video salvati (generata automaticamente)
└── assets/
    ├── cappello.png  # PNG con canale alpha
    └── occhiali.png
```

---

## Screenshot

Gli screenshot vengono salvati automaticamente nella cartella `screenshots/` con nome tipo `screenshot_20250524_153012.jpg`.

I video registrati vengono salvati nella stessa cartella come `video_20250524_153012.mp4`.
