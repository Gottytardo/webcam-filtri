#!/bin/bash

# script di avvio per webcam-filtri
# funziona su Linux, macOS e Raspberry Pi

cd "$(dirname "$0")"

# controlla se python3 è disponibile
if ! command -v python3 &> /dev/null; then
    echo "Errore: python3 non trovato. Installalo prima di continuare."
    exit 1
fi

# crea virtualenv se non esiste
if [ ! -d "venv" ]; then
    echo "Creo l'ambiente virtuale..."
    python3 -m venv venv
fi

# attiva il virtualenv
source venv/bin/activate

# installa dipendenze
echo "Installo le dipendenze..."
pip install -r requirements.txt --quiet

# crea cartella screenshot se manca
mkdir -p screenshots

# avvia l'app
echo "Avvio l'app..."
python3 main.py
