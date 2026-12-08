"""Color Detection
Detects the color of the pixel in the center of the camera frame.
Press ESC to quit.
"""
import cv2

CAMERA_INDEX = 0  # change to 1 if you use an external camera

cap = cv2.VideoCapture(CAMERA_INDEX)
if not cap.isOpened():
    print("Error: could not open the camera. Try another CAMERA_INDEX (0, 1, 2).")
    raise SystemExit(1)

while True:
    success, frame = cap.read()
    if not success:
        print("Could not read a frame from the camera.")
        break

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    height, width, _ = frame.shape

    center_x = int(width / 2)
    center_y = int(height / 2)

    # HSV value of the center pixel
    color_h, color_s, color_v = [int(v) for v in hsv_frame[center_y, center_x]]
    # H = Hue (0-179), S = Saturation (0-255), V = Value (0-255)

    if color_s < 30 and color_v > 200:
        color = "White"
    elif color_v < 40:
        color = "Black"
    elif color_s < 30:
        color = "Gray"
    elif color_h < 5 or color_h > 170:
        color = "Red"
    elif color_h < 22:
        color = "Orange"
    elif color_h < 38:
        color = "Yellow"
    elif color_h < 75:
        color = "Green"
    elif color_h < 95:
        color = "Cyan"
    elif color_h < 130:
        color = "Blue"
    else:
        color = "Violet/Magenta"

    print(f"HSV: H={color_h}, S={color_s}, V={color_v} -> Color: {color}")

    # Draw the text using the real color of the pixel
    b, g, r = [int(v) for v in frame[center_y, center_x]]
    cv2.putText(frame, color, (40, 90), cv2.FONT_HERSHEY_SIMPLEX, 2, (b, g, r), 4)
    cv2.circle(frame, (center_x, center_y), 10, (255, 0, 0), 6)

    cv2.imshow("Color Detection", frame)
    if cv2.waitKey(1) == 27:  # ESC
        break

cap.release()
cv2.destroyAllWindows()
