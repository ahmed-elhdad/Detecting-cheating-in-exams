# Detecting Cheating in Exams

A simple exam proctoring prototype that opens a webcam stream, detects a face, and flags suspicious behavior based on gaze direction and multiple-person detection.

## Features

- Login gate before activating the camera
- Webcam-based live face and gaze tracking
- Face landmark visualization on video frames
- Fallback face detection using OpenCV Haar cascades
- Visual status overlay: Safe, Suspicious, or Cheating

## Technologies and Libraries

- Python 3.8+ (recommended)
- OpenCV (`opencv-python`)
- MediaPipe (`mediapipe`)

## Installation

1. Clone the repository:

```bash
git clone https://github.com/<your-org>/Detecting-cheating-in-exams.git
cd "Detecting cheating in exams"
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Confirm the model file exists:

- `src/models/face_landmarker.task`

The application loads this model to perform face landmark detection.

## Usage

Run the application from the repository root:

```bash
python src/app.py
```

When the command runs, the terminal will prompt for login credentials. After successful login, the webcam window will open.

### Exiting

- Press `ESC` while the webcam window is active to stop the application.

## Authentication

The login system is implemented in `src/core/auth.py`.

### Default credentials

These accounts are defined in the `USERS` dictionary inside `src/core/auth.py`:

- `admin` / `admin123`
- `student` / `student123`

If you cannot find the password in the UI, open `src/core/auth.py` and check the `USERS` dictionary.

### Adding or changing users

To add a new account, edit `src/core/auth.py` and add a new entry, for example:

```python
USERS = {
    "admin": "admin123",
    "student": "student123",
    "newuser": "newpassword",
}
```

## Project Structure

- `src/app.py` — main application entry point
- `src/core/auth.py` — authentication and login prompt
- `src/core/camera.py` — webcam capture and face detection logic
- `src/core/logic.py` — cheating detection and status overlay
- `src/models/face_landmarker.task` — MediaPipe face landmark model asset

## Notes

- Make sure your webcam is connected and not in use by another application.
- If face landmarks are not detected, the project falls back to standard OpenCV face detection.
- This repository is a prototype and should not be used as a production-grade proctoring system.
