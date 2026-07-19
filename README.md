# Web Shut Down with Hand

![CI](https://github.com/bluepirsook25/hand-gesture-shutdown/actions/workflows/ci.yml/badge.svg)

A Python application that minimizes all your windows with a **thumbs-up gesture** 👍, detected in real time through your webcam using OpenCV and MediaPipe.

## Features

- Real-time hand tracking via webcam (MediaPipe Hands)
- Thumbs-up gesture recognition with pure, unit-tested detection logic
- Minimizes all windows on detection (Windows, via PowerShell)
- Fully automated test suite running in CI on every push

## Project Structure

```
hand-gesture-shutdown/
├── main.py               # App entry point: webcam loop + action
├── gestures.py           # Pure gesture-detection logic (no camera needed)
├── tests/
│   └── test_gestures.py  # Pytest unit tests for the gesture logic
├── .github/
│   └── workflows/
│       └── ci.yml        # GitHub Actions: runs pytest on every push/PR
└── requirements.txt
```

The gesture logic lives in `gestures.py` with **no OpenCV or MediaPipe imports**, so it can be unit-tested in CI without a webcam or heavy dependencies — a deliberate design-for-testability choice.

## Prerequisites

- Python 3.10 or later
- A webcam

## Installation

```bash
git clone https://github.com/bluepirsook25/hand-gesture-shutdown.git
cd hand-gesture-shutdown
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Show a thumbs-up 👍 to the camera to minimize all windows. Press `q` to quit.

## Testing & CI

The detection logic is covered by a pytest suite using synthetic MediaPipe-style landmarks (fixtures + parametrized tests + edge cases):

```bash
pip install pytest
pytest tests/ -v
```

Every push and pull request triggers the **GitHub Actions** workflow in `.github/workflows/ci.yml`, which runs the full suite on Python 3.10, 3.11, and 3.12.

## How It Works

1. **OpenCV** captures frames from the webcam.
2. **MediaPipe Hands** extracts 21 hand landmarks per frame.
3. `gestures.is_thumb_up()` checks that the thumb tip is above its IP joint while the other four fingertips are folded below their PIP joints (image y-axis points down).
4. On detection, all windows are minimized via PowerShell.

## License

Educational project — feel free to fork and experiment.
