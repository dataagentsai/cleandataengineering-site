"""Project 1, video analytics: camera or video file -> body points -> posture -> fall.

    python3 p1_video.py            webcam
    python3 p1_video.py clip.mp4   a recorded clip

No picture is saved or sent. Only numbers go into events.csv. Press Ctrl+C to stop.
"""
import csv
import sys
import time

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

from posture import Sample, detect_falls, features, posture


def main(source, model="pose_landmarker_lite.task"):
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        sys.exit(f"cannot open {source!r}")
    options = vision.PoseLandmarkerOptions(base_options=python.BaseOptions(model_asset_path=model),
                                           running_mode=vision.RunningMode.VIDEO, num_poses=1)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    start, frame_no, window, last_ms, reported = time.monotonic(), 0, [], -1, 0.0
    with vision.PoseLandmarker.create_from_options(options) as landmarker, open("events.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["t", "posture", "angle", "hip_y"])
        try:
            while True:
                ok, frame = cap.read()
                if not ok:
                    break
                t = frame_no / fps if isinstance(source, str) else time.monotonic() - start
                frame_no += 1
                ms = max(int(t * 1000), last_ms + 1)      # timestamps must keep increasing
                last_ms = ms
                image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                result = landmarker.detect_for_video(image, ms)
                h, w = frame.shape[:2]
                s = features(t, result.pose_landmarks[0], w, h) if result.pose_landmarks else Sample(t, 0.0, 0.0, False)
                out.writerow([f"{s.t:.2f}", posture(s), f"{s.angle:.0f}", f"{s.hip_y:.2f}"])
                window = [x for x in window if t - x.t <= 10] + [s]
                for fall_t in detect_falls(window):
                    if fall_t - reported > 5:
                        reported = fall_t
                        print(f"FALL at {fall_t:.1f} s")
        except KeyboardInterrupt:
            pass
    cap.release()
    print(f"{frame_no} frames, numbers saved to events.csv")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else 0)
