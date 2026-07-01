import cv2

from modules.detector import detect_objects

image = cv2.imread(
    r"D:\CricketHighlightsAi\datasets\cricket_frame.jpg"
)

detections = detect_objects(image)

print("Detections:", detections)