# virtual_mouse
Virtual Mouse using Hand Tracking (OpenCV + MediaPipe)
Control your mouse cursor using hand gestures captured through your webcam. Move your index finger to move the cursor, and bring your thumb and index finger together to perform a click — no physical mouse required.
🎥 How It Works
Captures live webcam feed using OpenCV
Detects hand landmarks using MediaPipe Hands
Tracks the index finger tip to move the cursor across the screen
Tracks the thumb tip and triggers a click when it comes close to the index finger
Uses PyAutoGUI to simulate mouse movement and clicks
🛠️ Tech Stack / Libraries Used
Library	Purpose
`opencv-python`	Webcam capture, image processing, drawing overlays
`mediapipe`	Hand landmark detection and tracking
`pyautogui`	Simulating mouse movement and clicks
⚠️ Python Version Compatibility
This is the most important part — MediaPipe does not yet support Python 3.13, so the script will fail to install or import on newer Python versions.
Python Version	Status
3.9 – 3.12	✅ Works (Python 3.12 recommended)
3.13+	❌ Fails — `mediapipe` has no available wheel for 3.13, `pip install mediapipe` will error out
If you're on Python 3.13 (the default with newer installers), you'll need to install Python 3.12 alongside it and create a virtual environment using that version specifically (steps below).
📦 Installation
1. Install Python 3.12 (if not already installed)
Download from python.org — make sure to grab 3.12.x, not 3.13.
2. Create a virtual environment using Python 3.12
```bash
# Windows
py -3.12 -m venv venv
venv\Scripts\activate

# macOS/Linux
python3.12 -m venv venv
source venv/bin/activate
```
3. Install dependencies
```bash
pip install opencv-python mediapipe pyautogui
```
Or using a `requirements.txt`:
```
opencv-python>=4.8.0
mediapipe>=0.10.0
pyautogui>=0.9.54
```
```bash
pip install -r requirements.txt
```
▶️ Usage
```bash
python virtual_mouse.py
```
A webcam window titled "Virtual Mouse" will open
Move your index finger to move the cursor
Bring your thumb and index finger tip close together to click
Press `q` to quit
> **Note:** Run with `python filename.py` — do not try to run this as an executable script (e.g. via shebang/`./filename.py`), especially on Windows/PowerShell, as this can cause execution errors.
🐞 Known Issues / Troubleshooting
Issue	Cause	Fix
`ERROR: No matching distribution found for mediapipe`	Running Python 3.13	Switch to Python 3.12 environment
Cursor is jittery / jumps erratically	Raw landmark coordinates used directly	Add smoothing (e.g. moving average) between frames
Click triggers repeatedly / too sensitive	Fixed pixel threshold (`< 20`) doesn't scale with distance from camera	Consider using normalized landmark distance instead of pixel distance
Webcam window doesn't open / black screen	Webcam in use by another app, or wrong camera index	Close other apps using webcam; try `cv2.VideoCapture(1)`
`pyautogui.moveTo` moves cursor to corner and triggers fail-safe exit	PyAutoGUI's fail-safe triggers at screen corners (0,0)	Keep hand tracking away from frame edges, or set `pyautogui.FAILSAFE = False` (use with caution)
🚀 Possible Improvements
Add cursor movement smoothing to reduce jitter
Use a proper "pinch distance" (normalized by hand size) instead of raw pixel threshold for clicks
Add right-click and scroll gestures
Add a toggle key to pause/resume tracking
📄 License
MIT License — feel free to use and modify.
