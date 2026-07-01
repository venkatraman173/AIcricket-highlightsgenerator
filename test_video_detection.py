import cv2
from modules.detector import detect_objects

video_path = r"D:\CricketHighlightsAi\uploads\Simmons and Russell Upset Hosts. India vs West Indies  ICC Mens WT20 Semi-Final 2016 - Highlights.mp4"

cap = cv2.VideoCapture(video_path)

frame_count = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    frame_count += 1

    if frame_count % 100 == 0:

        print(f"\nChecking Frame {frame_count}")

        detections = detect_objects(frame)

        print("Detections:", detections)

        if len(detections) > 0:
            print("Objects Found!")
            break

cap.release()