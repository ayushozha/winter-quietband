# Quietband

Inspect spectral power in a single recording and train a separate movement classifier for each participant.

Built for [Low Cost Motor Imagery Decoding for Rehab (Single Subject)](https://www.kaggle.com/competitions/low-cost-motor-imagery-decoding-for-rehab).

## Run locally

Run `python -m http.server 8000` in this folder. Open http://localhost:8000 in a browser. Run `node --test engine.test.mjs` for unit tests.

## Method

The interactive spectrum computes a Hann-windowed discrete Fourier transform of a one-second example at 250 Hz. The batch classifier extracts log powers from multiple frequency bands across eight channels, then fits one regularized logistic model per participant, using only that person’s training records. No label pooling occurs.

Use Python, NumPy and scikit-learn. Run python decode.py cues.csv. Build cues.csv from the official event markers with fields file,columns,start,subject,label,ID. Each row points to one local CSV with one header line, eight zero-based channel indices separated by spaces, a zero-based cue start row at 250 Hz, a subject identifier, the rest or move label or blank for test windows and the exact test ID. Preserve the organizer’s test ordering. Five seconds of samples per cue are required. Real markers and files are not bundled. Do not transfer records between competitions. The browser inspector uses synthetic signals only and has no clinical or device-control function.

## Scope

Enter Kaggle’s single-subject ML category. Confirm the organizer’s contact requirements, prepare cue markers from this competition only, run the single Python script and upload the ID and TARGET columns. No AutoML or cross-subject training.

The browser examples are synthetic. No credentials or external requests are needed for the demo. OpenAI Codex developed this project. The code is released under MIT. Fonts remain under their accompanying OFL licenses.
