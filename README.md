# Quietband

Inspect spectral power in a single recording and train a separate movement classifier for each participant.

[Open Quietband](https://winterlabs.srv1165436.hstgr.cloud/quietband/) · [Watch the 18-second film](https://winterlabs.srv1165436.hstgr.cloud/quietband/watch.html) · [Read the project notes](projects/quietband/README.md)

[![Quietband film poster](projects/quietband/poster.jpg)](https://winterlabs.srv1165436.hstgr.cloud/quietband/watch.html)

Built for [Low Cost Motor Imagery Decoding for Rehab (Single Subject)](https://www.kaggle.com/competitions/low-cost-motor-imagery-decoding-for-rehab). OpenAI Codex developed the project and tests at Ayush Ojha’s request. See the [full credits and limitations](projects/quietband/README.md) for the methods, data and tools used.

## Run locally

Use Node.js 22 or newer and Python 3.12 from the repository root. The browser build uses Node's built-in modules.

```sh
npm test
npm run build
npm start
```

Open [the local app](http://127.0.0.1:8090/quietband/). The server binds to loopback. The film streams from Winter Labs.

## Browser checks

In a Python virtual environment, run these commands after the build. The test starts its own server for desktop and mobile checks.

```sh
python -m pip install -r test/requirements.txt
python -m playwright install chromium
python test/flows.py quietband
```

To test the hosted app and film playback, run `python test/flows.py quietband --url https://winterlabs.srv1165436.hstgr.cloud --video`.

## Source and film

The [application source](projects/quietband/) matches the [deployed project snapshot](https://github.com/ayushozha/winter-labs-2026/tree/b21299f648ce3968fce68ecfe7f3cfbda9ffd1f2/projects/quietband/) byte for byte. The per-project build and test runner are adapted for this repository.

The [Motion Studio composition](https://github.com/ayushozha/winter-labs-2026/tree/b21299f648ce3968fce68ecfe7f3cfbda9ffd1f2/motion/quietband) includes the creative brief and render checks. [Download the MP4](https://winterlabs.srv1165436.hstgr.cloud/films/quietband.mp4). The film’s SHA-256 digest is `bc5298fd760a6526da4db5f2902dbf469a41c16ab8a50d6be561e90c92a7f401`.
