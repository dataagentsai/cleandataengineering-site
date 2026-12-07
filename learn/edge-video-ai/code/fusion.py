"""Combine camera and sensors into alerts, and score them against the truth. Pure functions."""
from posture import detect_falls
from sensors import bed_occupied, quiet_alerts


def video_only(scenario):
    return [(t, "fall") for t in detect_falls(scenario["samples"])]


def fused(scenario):
    """Camera falls, minus those explained by the bed sensor, plus long silences where no camera can see."""
    events = scenario["events"]
    alerts = [(t, "fall") for t in detect_falls(scenario["samples"]) if not bed_occupied(events, t)]
    alerts += [(t, "check") for t, _room in quiet_alerts(events, scenario["end"])]
    return sorted(alerts)


def score(scenarios, system):
    """truth is a list of (time, latest acceptable alert time). Returns caught, missed, false alarms, delays."""
    caught = missed = false = 0
    delays = []
    for sc in scenarios:
        unused = [t for t, _kind in system(sc)]
        for start, deadline in sc["truth"]:
            hit = next((t for t in unused if start <= t <= deadline), None)
            if hit is None:
                missed += 1
            else:
                caught += 1
                delays.append(hit - start)
                unused.remove(hit)
        false += len(unused)
    return {"caught": caught, "missed": missed, "false": false,
            "worst_delay": max(delays) if delays else None}
