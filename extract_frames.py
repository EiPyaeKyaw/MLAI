import cv2
import os

# =========================
# CONFIG
# =========================
VIDEO_PATH = "egg_tart/egg_tart_v1.mp4"     # path to your video
OUTPUT_DIR = "egg_tart_v1"       # folder to save frames
TARGET_FPS = 1                    # frames per second you want
IMAGE_FORMAT = "png"               # png or jpg
# =========================

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Open video
cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    raise IOError("Error opening video file")

# Original video FPS
video_fps = cap.get(cv2.CAP_PROP_FPS)
frame_interval = int(round(video_fps / TARGET_FPS))

frame_count = 0
saved_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Save every Nth frame
    if frame_count % frame_interval == 0:
        filename = f"frame_{saved_count:04d}.{IMAGE_FORMAT}"
        filepath = os.path.join(OUTPUT_DIR, filename)
        cv2.imwrite(filepath, frame)
        saved_count += 1

    frame_count += 1

cap.release()
print(f"Done! Extracted {saved_count} frames.")
