"""Scripted days for testing the logic without a camera. They are invented, so they prove the logic
works as written, not that it works in a real home. Replace them with your own recordings."""
from posture import Sample
from sensors import Event

UP, DOWN, SIT = (10.0, 0.45), (85.0, 0.80), (20.0, 0.62)


def track(*segments, hz=5):
    """segments: (pose, seconds to move into it, seconds to stay). pose None means not visible."""
    out, t, prev = [], 0.0, None
    for pose, move, stay in segments:
        steps = int(move * hz)
        for i in range(1, steps + 1):
            if prev and pose:
                f = i / steps
                out.append(Sample(t, prev[0] + (pose[0] - prev[0]) * f, prev[1] + (pose[1] - prev[1]) * f, True))
            t += 1 / hz
        for _ in range(int(stay * hz)):
            out.append(Sample(t, pose[0], pose[1], True) if pose else Sample(t, 0.0, 0.0, False))
            t += 1 / hz
        prev = pose
    return out


def scenario(name, samples=(), events=(), truth=(), end=None):
    samples, events = list(samples), list(events)
    last = max([s.t for s in samples] + [e.t for e in events] + [0.0])
    return {"name": name, "samples": samples, "events": events, "truth": list(truth), "end": end or last}


ALL = [
    scenario("walks around", track((UP, 0, 10))),
    scenario("sits on a chair", track((UP, 0, 5), (SIT, 1, 10))),
    scenario("lies on the floor slowly to exercise", track((UP, 0, 5), (DOWN, 4, 10))),
    scenario("bends to pick something up", track((UP, 0, 5), (DOWN, 0.8, 1), (UP, 0.8, 5))),
    scenario("drops onto the bed", track((UP, 0, 5), (DOWN, 0.8, 10)), [Event(7.0, "bed", 1)]),
    scenario("falls and stays down", track((UP, 0, 5), (DOWN, 0.6, 12)), truth=[(5.0, 30.0)]),
    scenario("falls and gets straight up", track((UP, 0, 5), (DOWN, 0.6, 1), (UP, 1, 8))),
    scenario("falls in the bathroom, where there is no camera",
             events=[Event(0, "motion", "hall"), Event(60, "motion", "bathroom")],
             truth=[(60, 60 + 25 * 60)], end=2 * 3600),
    scenario("goes out for the day",
             events=[Event(0, "motion", "hall"), Event(30, "door", "out")], end=6 * 3600),
    scenario("sleeps all night",
             events=[Event(0, "motion", "bedroom"), Event(60, "bed", 1)], end=8 * 3600),
]
