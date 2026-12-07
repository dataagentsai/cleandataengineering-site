"""Download a pose model listed on the MediaPipe Pose Landmarker page. Run: python3 get_model.py [lite|full|heavy]"""
import sys
import urllib.request

URL = "https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-{0}/resolve/main/pose_landmarker_{1}.task"

if __name__ == "__main__":
    size = sys.argv[1] if len(sys.argv) > 1 else "lite"
    if size not in ("lite", "full", "heavy"):
        sys.exit("choose lite, full or heavy")
    out = f"pose_landmarker_{size}.task"
    urllib.request.urlretrieve(URL.format(size.capitalize(), size), out)
    print("saved", out)
