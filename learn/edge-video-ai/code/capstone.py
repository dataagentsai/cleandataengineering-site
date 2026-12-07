"""The hard problem, in miniature: run every scripted day through two designs and compare them.

    python3 capstone.py        (standard library only: no camera, no model, no network)
"""
from fusion import fused, score, video_only
from scenarios import ALL


def main():
    for name, system in (("camera only", video_only), ("camera and sensors", fused)):
        r = score(ALL, system)
        print(f"{name:20} caught {r['caught']}  missed {r['missed']}  false alarms {r['false']}  "
              f"slowest {r['worst_delay']:.0f} s")
    print("\nPer scenario (camera and sensors):")
    for sc in ALL:
        alerts = ", ".join(f"{kind} at {t:.0f}s" for t, kind in fused(sc)) or "no alert"
        print(f"  {sc['name']:50} {alerts}")


if __name__ == "__main__":
    main()
