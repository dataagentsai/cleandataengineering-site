# Video, edge and IoT AI: reference code

Tutorial: https://cleandataengineering.ai/learn/edge-video-ai/

## Run without any hardware or installs

    python3 -m unittest -v      # table-driven tests
    python3 capstone.py         # camera only against camera plus sensors
    python3 p3_iot.py           # simulated home sensors

## Run with a camera or a video clip

    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt
    python3 get_model.py lite
    python3 p1_video.py            # webcam, or: python3 p1_video.py clip.mp4
    python3 p2_edge_bench.py       # or with your clip

## Limits

The scripted scenarios are invented. They show that the logic behaves as written, not that it works in a
real home. This is learning code, not a safety or medical device. Record only people who agreed to it.
