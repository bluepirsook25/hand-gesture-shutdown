"""Web Shut Down with Hand - entry point.

Captures webcam video, detects a thumbs-up gesture using MediaPipe,
and minimizes all windows when the gesture is detected (Windows).

Run:  python main.py   (press 'q' to quit)
"""

import os

import cv2
import mediapipe as mp

from gestures import is_thumb_up

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils


def main():
    hands = mp_hands.Hands(max_num_hands=1)
    cap = cv2.VideoCapture(0)

    try:
        while True:
            success, img = cap.read()
            if not success:
                print("Could not read from webcam.")
                break

            img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
            results = hands.process(img_rgb)

            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    mp_draw.draw_landmarks(
                        img, hand_landmarks, mp_hands.HAND_CONNECTIONS
                    )
                    if is_thumb_up(hand_landmarks.landmark):
                        print("Thumbs up detected! Minimizing all windows...")
                        os.system(
                            'powershell -command '
                            '"(New-Object -ComObject Shell.Application).MinimizeAll()"'
                        )
                        break

            cv2.imshow("Thumb Detection", img)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
