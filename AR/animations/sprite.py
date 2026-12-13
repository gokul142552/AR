import time
import os
import json


def animation_engine(sprite, hold, delay=0.05):
    for _ in range(hold):
        print("\033[H\033[2J", end="", flush=True)
        print(sprite)
        time.sleep(delay)


def animate(cycles, frames, delays, hold):
    print("\x1b[?25l", end="", flush=True)

    try:
        for j in range(cycles):
            for i in range(len(frames)):
                animation_engine(
                    sprite=frames[i],
                    hold=hold,
                    delay=delays[i],
                )
                print("\033[0m", end="")

            time.sleep(0.5)
    finally:
        print("\x1b[?25h", end="", flush=True)


def load(path):
    os.system("clear")

    with open(path, "r") as file:
        data = json.load(file)

    frames = data["frames"]
    frame = [f["sprite"] for f in frames]
    delay = [f["delays"] for f in frames]

    cycle = data["metadata"]["cycle"]
    hold = data["metadata"].get("hold", 5)

    animate(
        cycles=cycle,
        frames=frame,
        delays=delay,
        hold=hold,
    )
