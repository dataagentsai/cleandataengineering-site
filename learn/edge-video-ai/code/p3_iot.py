"""Project 3, IoT AI: a simulated home sends sensor messages and a watcher decides when to worry.

    python3 p3_iot.py            all in one process, standard library only
    python3 p3_iot.py --mqtt     publish through a broker on localhost (needs paho-mqtt and a broker)

The simulated day is compressed: one printed hour takes no real time.
"""
import json
import sys

from sensors import Event, quiet_alerts

DAY = [
    Event(7 * 3600, "motion", "bedroom"), Event(7 * 3600 + 300, "motion", "kitchen"),
    Event(7 * 3600 + 2400, "motion", "hall"), Event(8 * 3600, "motion", "bathroom"),
    # nothing more: the person has not come out of the bathroom
]


def message(e):
    return f"home/{e.sensor}", json.dumps({"t": e.t, "value": e.value})


def parse(topic, payload):
    body = json.loads(payload)
    return Event(body["t"], topic.split("/")[1], body["value"])


def watch(events, end):
    return [f"check on them: no movement since {int((t - 1200) // 3600):02d}:00 in the {room}"
            if room == "bathroom" else f"check on them: quiet in the {room}" for t, room in quiet_alerts(events, end)]


def via_mqtt():
    import paho.mqtt.client as mqtt
    import paho.mqtt.publish as publish
    seen = []
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_message = lambda _c, _u, m: seen.append(parse(m.topic, m.payload))
    client.connect("localhost")
    client.subscribe("home/#", qos=1)
    client.loop_start()
    publish.multiple([{"topic": a, "payload": b, "qos": 1} for a, b in map(message, DAY)], hostname="localhost")
    import time
    time.sleep(1)
    client.loop_stop()
    return seen


if __name__ == "__main__":
    events = via_mqtt() if "--mqtt" in sys.argv else [parse(*message(e)) for e in DAY]
    print(f"{len(events)} messages received")
    for line in watch(events, 9 * 3600) or ["all normal"]:
        print(line)
