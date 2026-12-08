"""Finger Counting
Counts the raised fingers of one hand using MediaPipe Hands.
Press ESC to quit.
"""
import cv2
import mediapipe as mp

CAMERA_INDEX = 0

cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Error: could not open the camera. Try another CAMERA_INDEX (0, 1, 2).")
    raise SystemExit(1)

mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mpDraw = mp.solutions.drawing_utils

# Landmark ids of the fingertips: thumb, index, middle, ring, pinky
tipIds = [4, 8, 12, 16, 20]

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)  # mirror view
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            h, w, _ = img.shape
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                lmList.append([id, int(lm.x * w), int(lm.y * h)])

            mpDraw.draw_landmarks(img, handLms, mpHands.HAND_CONNECTIONS)

            fingers = []

            # Thumb: compared on the X axis
            # (works for a right hand with the palm facing the camera)
            if lmList[tipIds[0]][1] < lmList[tipIds[0] - 2][1]:
                fingers.append(1)
            else:
                fingers.append(0)

            # Other 4 fingers: tip above the joint (smaller Y) = raised
            for tip in range(1, 5):
                if lmList[tipIds[tip]][2] < lmList[tipIds[tip] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)

            totalFingers = fingers.count(1)
            print(totalFingers)
            cv2.putText(img, f"{totalFingers}", (40, 80), cv2.FONT_HERSHEY_SIMPLEX,
                        3, (0, 0, 255), 6)

            # Highlight the index fingertip
            cv2.circle(img, (lmList[8][1], lmList[8][2]), 10, (0, 255, 0), cv2.FILLED)

    cv2.imshow("Finger Counting", img)
    if cv2.waitKey(5) & 0xFF == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
