from pathlib import Path
import cv2 

VIDEO_PATH = str(Path(__file__).resolve().parents[2] / "assets" / "screen_recording.mp4")

cap = cv2.VideoCapture(VIDEO_PATH)

while cap.isOpened():

    ret, frame = cap.read() 
    if not ret:
        break 

    cv2.imshow("video", frame) 
    key = cv2.waitKey(1) 

    print("Key: ", key) 

cap.release()
cv2.destroyAllWindows()