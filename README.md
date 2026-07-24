# Hand Gesture LED Controller (OpenCV + Arduino)

A real-time computer vision project that uses MediaPipe and `cvzone` to detect raised hand fingers and trigger individual LEDs connected to an Arduino via serial communication.

---

## 🛠️ Project Structure

```text
opencv + arduino/
├── arduino/
│   └── gesture_control.ino    # Arduino C++ sketch
├── python/
│   └── gesture.py            # Main Python computer vision script
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

---

## 📌 Pin Mapping

| Finger | Arduino Pin | Serial Signal |
| :--- | :--- | :--- |
| **Thumb** | Pin 7 | `10000` |
| **Index** | Pin 8 | `01000` |
| **Middle** | Pin 9 | `00100` |
| **Ring** | Pin 10 | `00010` |
| **Pinky** | Pin 11 | `00001` |

---

## 🚀 How to Run

1. **Upload Arduino Code:** Open `arduino/gesture_control.ino` in Arduino IDE, select your board and port, and click Upload. Close Arduino IDE when done.
2. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run Python App:**
   ```bash
   python python/gesture.py
   ```