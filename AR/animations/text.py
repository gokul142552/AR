import sys
import time
import re

def animation(text, delay=0.015, space=True, wbw=False):
    print("\033[?25l", end="")
    if not wbw:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
    else:
        WBW = re.split(r'(\s+)', text)
        for part in WBW:
            sys.stdout.write(part)
            sys.stdout.flush()
            if part.strip():
                time.sleep(delay)

    print("\033[?25h", end="")
    if space:
        print()
