from .utils import pad, vlen
from .animations.text import animation
from .color import colors


class Draw:
    def box(self, title="Default Title", *texts, delay=0.015, wbw=False):
        if not texts:
            texts = ("Default Label",)

        title = "╔═══>>> <<<  " + title + "  >>> <<<═══╗"
        titlewidth = vlen(title)
        textwidth = max(vlen(text) for text in texts)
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

    def bar(self, total, current, fill="━", empty="─",
            label="", ending="", width=10):

        if total <= 0:
            raise ValueError("total must be greater than 0")

        current = max(0, min(current, total))
        pct = current / total * 100
        filled = int(pct / 100 * width)

        color = (
            colors["red"] if pct <= 35 else
            colors["yellow"] if pct <= 60 else
            colors["white"]
        )

        bars = (
            color + fill * filled +
            colors["reset"] +
            empty * (width - filled)
        )

        return f"{label}  {bars} {current}{ending}"
