"""Video analytics logic: from body points to "a fall happened". Pure functions, no camera, no model.

A frame becomes one Sample. A fall is: upright, then down within a short time, with the hips dropping,
and then staying down. Sitting down slowly, or getting straight back up, is not a fall.
"""
import math
from collections import namedtuple

# t seconds, torso angle from vertical in degrees, hip height as a fraction of the frame (0 top, 1 bottom)
Sample = namedtuple("Sample", "t angle hip_y visible")

SHOULDERS, HIPS = (11, 12), (23, 24)   # MediaPipe Pose landmark numbers


def features(t, landmarks, width, height, min_visibility=0.5):
    """landmarks: 33 items with .x .y .visibility, x and y as fractions of the frame."""
    points = [landmarks[i] for i in SHOULDERS + HIPS]
    if min(p.visibility for p in points) < min_visibility:
        return Sample(t, 0.0, 0.0, False)
    sx = (points[0].x + points[1].x) / 2 * width
    sy = (points[0].y + points[1].y) / 2 * height
    hx = (points[2].x + points[3].x) / 2 * width
    hy = (points[2].y + points[3].y) / 2 * height
    angle = math.degrees(math.atan2(abs(sx - hx), hy - sy))  # 0 = upright, 90 = flat
    return Sample(t, angle, hy / height, True)


def posture(sample, upright_max=35.0, down_min=55.0):
    if not sample.visible:
        return "unknown"
    if sample.angle <= upright_max:
        return "upright"
    if sample.angle >= down_min:
        return "down"
    return "between"


def detect_falls(samples, max_drop_seconds=1.5, min_hip_drop=0.15, hold_seconds=3.0):
    """Return the times at which falls are confirmed."""
    falls = []
    last_upright = None
    candidate = None          # time the person went down quickly
    for s in samples:
        state = posture(s)
        if state == "upright":
            last_upright, candidate = s, None
        elif state == "down":
            if (candidate is None and last_upright is not None
                    and s.t - last_upright.t <= max_drop_seconds
                    and s.hip_y - last_upright.hip_y >= min_hip_drop):
                candidate = s.t
                last_upright = None           # one candidate per upright period
            if candidate is not None and s.t - candidate >= hold_seconds:
                falls.append(s.t)
                candidate = None
    return falls
