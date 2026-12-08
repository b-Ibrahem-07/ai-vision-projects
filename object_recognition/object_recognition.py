"""Object Recognition
Uses the SSD MobileNet V3 model (trained on COCO, 80 classes) with OpenCV DNN.

Usage:
    python object_recognition.py              -> live camera
    python object_recognition.py person.png   -> single image
Press ESC to quit.
"""
import os
import sys
import cv2

CAMERA_INDEX = 0
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")


def load_model():
    with open(os.path.join(MODELS_DIR, "coco.names"), "rt") as f:
        class_names = f.read().rstrip("\n").split("\n")

    config_path = os.path.join(MODELS_DIR, "ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt")
    weights_path = os.path.join(MODELS_DIR, "frozen_inference_graph.pb")

    net = cv2.dnn_DetectionModel(weights_path, config_path)
    net.setInputSize(320, 320)
    net.setInputScale(1.0 / 127.5)
    net.setInputMean((127.5, 127.5, 127.5))
    net.setInputSwapRB(True)
    return net, class_names


def draw_detections(img, net, class_names, threshold=0.5):
    class_ids, confs, boxes = net.detect(img, confThreshold=threshold)
    if len(class_ids) != 0:
        for class_id, conf, box in zip(class_ids.flatten(), confs.flatten(), boxes):
            cv2.rectangle(img, box, color=(0, 255, 0), thickness=2)
            label = f"{class_names[class_id - 1]} {conf:.0%}"
            cv2.putText(img, label, (box[0] + 10, box[1] + 20),
                        cv2.FONT_HERSHEY_COMPLEX, 0.7, (0, 255, 0), thickness=2)
    return img


def run_image(path):
    net, class_names = load_model()
    img = cv2.imread(path)
    if img is None:
        print(f"Error: could not read image '{path}'")
        return
    img = draw_detections(img, net, class_names)
    cv2.imshow("Object Recognition", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


def run_camera():
    net, class_names = load_model()
    cam = cv2.VideoCapture(CAMERA_INDEX)
    cam.set(3, 740)
    cam.set(4, 580)
    if not cam.isOpened():
        print("Error: could not open the camera. Try another CAMERA_INDEX (0, 1, 2).")
        return

    while True:
        success, img = cam.read()
        if not success:
            break
        img = draw_detections(img, net, class_names)
        cv2.imshow("Object Recognition", img)
        if cv2.waitKey(1) == 27:  # ESC
            break

    cam.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_image(sys.argv[1])
    else:
        run_camera()
