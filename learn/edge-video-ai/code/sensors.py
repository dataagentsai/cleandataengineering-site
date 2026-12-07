"""IoT logic: cheap sensors that see what a camera cannot, such as a bathroom. Pure functions.

An Event is (t seconds, sensor, value). Sensors used here:
  motion  value = room name, sent when movement is seen
  bed     value = 1 someone is on the bed, 0 not
  door    value = "out" or "in" for the front door
"""
from collections import namedtuple

Event = namedtuple("Event", "t sensor value")

QUIET_LIMIT = {"bathroom": 20 * 60, "default": 45 * 60}


def bed_occupied(events, t, grace=5.0):
    """Was someone on the bed at time t, allowing a few seconds for the sensor to report?"""
    state = 0
    for e in events:
        if e.sensor == "bed" and e.t <= t + grace:
            state = e.value
    return state == 1


def quiet_alerts(events, end, limits=QUIET_LIMIT):
    """Alert once when someone is at home, out of bed, and nothing has moved for too long."""
    alerts = []
    room, since, in_bed, away, raised = None, 0.0, False, False, False

    def check(now):
        nonlocal raised
        if room is None or in_bed or away or raised:
            return
        limit = limits.get(room, limits["default"])
        if now - since >= limit:
            alerts.append((since + limit, room))
            raised = True

    for e in sorted(events, key=lambda x: x.t):
        check(e.t)
        if e.sensor == "motion":
            room, since, away, raised = e.value, e.t, False, False
        elif e.sensor == "bed":
            in_bed, since, raised = e.value == 1, e.t, False
        elif e.sensor == "door":
            away, since, raised = e.value == "out", e.t, False
    check(end)
    return alerts
