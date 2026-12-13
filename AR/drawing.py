from wcwidth import wcswidth
from .utils import pad
from .animations.text import animation


def draw(title="Default Title", *texts, delay=0.015, wbw=False):
    if not texts:
        texts = ("Default Label",)

    title = "╔═══>>> <<<  " + title + "  >>> <<<═══╗"
    titlewidth = wcswidth(title)
    textwidth = max(wcswidth(text) for text in texts)
    width = max(titlewidth, textwidth)
    border = "═" * (width + 4)

    print()
    print(title)
    print("╔" + border + "╗")

    for text in texts:
        animation(
            "║  " + pad(text, width) + "  ║",
            delay=delay,
            wbw=wbw
        )

    print("╚" + border + "╝")
    print()
