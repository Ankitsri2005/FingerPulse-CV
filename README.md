# ⚡ FingerPulse-CV — Real-Time Hand Gesture LED Controller

A real-time computer vision and hardware automation system that tracks hand landmarks via webcam and maps individual finger gestures to physical output pins on an Arduino board using Serial communication.

---

## 📽️ Project Demo Video

[![Watch Project Demo](https://img.shields.io/badge/Watch_Demo_Video-Google_Drive-blue?style=for-the-badge&logo=googledrive)](https://drive.google.com/file/d/1DMZ6PgiBKoz5xTfqyu5Uxtv8fDWeOTFD/view?usp=sharing)

> 📹 **[Click here to view the live hardware demonstration video](https://drive.google.com/file/d/1DMZ6PgiBKoz5xTfqyu5Uxtv8fDWeOTFD/view?usp=sharing)** showing real-time finger detection and LED pin toggling!

---

## 💡 Overview & How It Works

1. **Vision Processing (Python):** 
   - Captures video feed via webcam.
   - Utilizes MediaPipe & `cvzone` to detect hand landmarks and track individual finger states (Thumb, Index, Middle, Ring, Pinky).
   - Generates a dynamic **5-bit binary string** (e.g., `10000` for Thumb only, `01000` for Index only).

2. **Serial Bridge:**
   - Transmits encoded 5-bit strings over USB Serial (`COM7`, 9600 Baud) to the connected Arduino microcontroller.

3. **Hardware Execution (Arduino C++):**
   - Parses incoming serial packets and maps bit values to corresponding digital output pins (`7` through `11`), lighting up the designated LEDs in real time.

---

## 📌 Pin Mapping & Serial Protocols

| Finger | Hand State | Arduino Output Pin | Serial Payload |
| :--- | :---: | :---: | :---: |
| **Thumb** | 👍 | **Pin 7** | `10000` |
| **Index** | ☝️ | **Pin 8** | `01000` |
| **Middle** | 🖕 | **Pin 9** | `00100` |
| **Ring** | 💍 | **Pin 10** | `00010` |
| **Pinky** | 🤙 | **Pin 11** | `00001` |

---

## 🛠️ Project Structure

```text
FingerPulse-CV/
├── arduino/
│   └── gesture_control.ino   # Arduino C++ microcontroller code
├── python/
│   └── gesture.py           # OpenCV/MediaPipe computer vision script
├── requirements.txt          # Python package dependencies
└── README.md                 # Project documentation & guide
