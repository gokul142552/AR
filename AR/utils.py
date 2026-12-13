from wcwidth import wcswidth

def pad(text, width):
    return text + " " * max(0, width - wcswidth(text))
