import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'

import cv2
import serial
import time
import math
from cvzone.HandTrackingModule import HandDetector

# --- Step 1: Setup Serial Connection with Arduino ---
COM_PORT = 'COM7'
BAUD_RATE = 9600

try:
    arduino = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)
    print(f"SUCCESS: Arduino connected on {COM_PORT}!")
except Exception as e:
    print(f"ERROR: Could not connect to Arduino on {COM_PORT}.")
    print(f"Details: {e}")
    exit()

# --- Step 2: Initialize Hand Detector ---
detector = HandDetector(detectionCon=0.8, maxHands=1)

# --- Step 3: Initialize Camera ---
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    cap = cv2.VideoCapture(1)

if not cap.isOpened():
    print("ERROR: Could not access webcam.")
    arduino.close()
    exit()

print("SUCCESS: Camera active! Press 'q' on the video window to quit.")

last_finger_states = [-1, -1, -1, -1, -1]

# --- Step 4: Main Detection Loop ---
while True:
    success, img = cap.read()
    if not success:
        time.sleep(0.1)
        continue

    img = cv2.flip(img, 1)
    hands, img = detector.findHands(img, draw=True)

    # State: [Thumb, Index, Middle, Ring, Pinky]
    finger_states = [0, 0, 0, 0, 0]

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]

        # 1. Thumb Check
        thumb_tip_dist = math.hypot(lmList[4][0] - lmList[5][0], lmList[4][1] - lmList[5][1])
        thumb_ip_dist = math.hypot(lmList[3][0] - lmList[5][0], lmList[3][1] - lmList[5][1])
        if thumb_tip_dist > thumb_ip_dist:
            finger_states[0] = 1

        # 2. Index, Middle, Ring, Pinky Check
        tip_ids = [8, 12, 16, 20]
        pip_ids = [6, 10, 14, 18]
        for idx, (tip_id, pip_id) in enumerate(zip(tip_ids, pip_ids), start=1):
            if lmList[tip_id][1] < lmList[pip_id][1]:
                finger_states[idx] = 1

        # Draw UI Badges
        labels = ["THU", "IND", "MID", "RIN", "PIN"]
        for i, status in enumerate(finger_states):
            color = (0, 255, 0) if status == 1 else (50, 50, 50)
            x_pos = 50 + (i * 90)
            cv2.rectangle(img, (x_pos, 420), (x_pos + 80, 460), color, cv2.FILLED)
            cv2.putText(img, labels[i], (x_pos + 12, 448),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    # Send 5-bit string to Arduino ONLY when state changes
    if finger_states != last_finger_states:
        # Converts list [1, 0, 0, 0, 0] -> string "10000"
        data_str = "".join(map(str, finger_states))
        try:
            arduino.write((data_str + '\n').encode())
            print(f"Sent pattern to Arduino: {data_str}")
        except Exception as e:
            print(f"Serial write error: {e}")
        last_finger_states = finger_states

    cv2.imshow("Hand Gesture LED Controller", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()