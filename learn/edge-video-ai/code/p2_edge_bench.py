"""Project 2, edge AI: how fast is each model at each picture size on this machine?

    python3 get_model.py lite && python3 get_model.py full
    python3 p2_edge_bench.py [clip.mp4]

Without a clip it uses blank frames. Blank frames have no person, so use your own clip for real numbers.
"""
import os
import sys
import time

import cv2
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

SIZES = [(320, 240), (640, 480), (1280, 720)]


def frames(source, size, count):
    if source:
        cap = cv2.VideoCapture(source)
        got = []
        while len(got) < count:
            ok, frame = cap.read()
            if not ok:
                break
            got.append(cv2.cvtColor(cv2.resize(frame, size), cv2.COLOR_BGR2RGB))
        cap.release()
        if not got:
            sys.exit(f"cannot read {source!r}")
        return got
    return [np.zeros((size[1], size[0], 3), dtype=np.uint8) for _ in range(count)]


def bench(model, imgs):
    options = vision.PoseLandmarkerOptions(base_options=python.BaseOptions(model_asset_path=model),
                                           running_mode=vision.RunningMode.VIDEO)
    times, found = [], 0
    with vision.PoseLandmarker.create_from_options(options) as lm:
        for i, img in enumerate(imgs):
            image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img)
            t0 = time.perf_counter()
            found += bool(lm.detect_for_video(image, i * 33).pose_landmarks)
            times.append((time.perf_counter() - t0) * 1000)
    times = sorted(times[5:] or times)            # drop warm-up frames
    return times[len(times) // 2], times[int(len(times) * 0.95)], found / len(imgs)


if __name__ == "__main__":
    source = sys.argv[1] if len(sys.argv) > 1 else None
    models = [m for m in (f"pose_landmarker_{s}.task" for s in ("lite", "full", "heavy")) if os.path.exists(m)]
    if not models:
        sys.exit("no model found: run python3 get_model.py lite")
    print(f"{'model':28}{'size':12}{'median ms':>10}{'p95 ms':>9}{'person found':>14}")
    for model in models:
        for size in SIZES:
            med, p95, found = bench(model, frames(source, size, 100))
            print(f"{model:28}{size[0]}x{size[1]:<8}{med:10.1f}{p95:9.1f}{found:13.0%}")
