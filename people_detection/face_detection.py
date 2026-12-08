"""People (Face) Detection
Detects faces with MediaPipe and shows how many people are in the frame.
Press ESC to quit.
"""
import cv2
import mediapipe as mp

CAMERA_INDEX = 0

mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Error: could not open the camera. Try another CAMERA_INDEX (0, 1, 2).")
    raise SystemExit(1)

with mp_face_detection.FaceDetection(
        model_selection=0, min_detection_confidence=0.4) as face_detection:

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        # MediaPipe expects RGB images
        image.flags.writeable = False
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = face_detection.process(image)

        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        faces = 0
        if results.detections:
            faces = len(results.detections)
            for detection in results.detections:
                mp_drawing.draw_detection(image, detection)

        cv2.putText(image, f"{faces}", (70, 100), cv2.FONT_HERSHEY_COMPLEX,
                    3, (0, 255, 0), 4)
        print(f"People detected: {faces}")

        cv2.imshow("People (Face) Detection", image)
        if cv2.waitKey(5) & 0xFF == 27:  # ESC
            break

cap.release()
cv2.destroyAllWindows()
