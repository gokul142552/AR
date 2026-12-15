import re
from wcwidth import wcswidth

_ANSI = re.compile(r"\x1b\[[0-9;]*m")

def vlen(s):
    return max(0, wcswidth(_ANSI.sub("", s)))

def pad(text, width):
    return text + " " * (width - vlen(text))
