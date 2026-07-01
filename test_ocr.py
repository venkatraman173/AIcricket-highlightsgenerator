import cv2
from modules.scoreboard_ocr import extract_score

image_path = r"D:\CricketHighlightsAi\datasets\test_scoreboard.jpg"

image = cv2.imread(image_path)

if image is None:
    print("Image not found:", image_path)
else:
    text = extract_score(image)
    print("\nDetected Text:")
    print(text)