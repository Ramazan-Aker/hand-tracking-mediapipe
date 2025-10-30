# 🖐️ Hand Tracking with MediaPipe

This project uses **OpenCV**, **MediaPipe**, and **PyAutoGUI** to perform real-time **hand detection**, **finger counting**, and **mouse cursor control** using your webcam.

---

## ✨ Features

- 🔍 Detects hands and draws hand landmarks in real time  
- ✋ Displays how many hands are detected  
- 🧮 Counts how many fingers are open or closed  
- 🖱️ Moves your computer mouse using your index finger position  
- 💾 Saves a screenshot by pressing the **S** key  
- ⚡ Shows live FPS (frames per second)

---

## 🛠️ Requirements

Before running the project, install the required libraries:

'''bash
pip install -r requirements.txt
requirements.txt


opencv-python
mediapipe
pyautogui

▶️ Usage
Make sure your webcam is connected.

Run the Python file:
python hand_tracking.py

Controls:

Press Q → Quit the program

Press S → Save a screenshot (stored in the screenshots/ folder)

📸 Screenshots Folder
All screenshots captured during execution are automatically saved inside a folder named screenshots/.
If it doesn’t exist, it will be created automatically.

⚙️ How It Works
MediaPipe Hands model detects 21 landmarks on each hand.

The program calculates finger positions to determine whether the hand is open or closed.

The index finger tip is mapped to your screen’s width and height using PyAutoGUI to move the cursor.

FPS is calculated using timestamps between frames and displayed in real time.

🧠 Author
Developed by: Ramazan Aker
Project File: hand_tracking.py
Language: Python 3.9+
Frameworks: MediaPipe, OpenCV, PyAutoGUI

📜 License
This project is released under the MIT License.
You are free to modify, distribute, and use it for both personal and educational purposes.