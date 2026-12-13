from .animations.text import animation
from .drawing import draw as _draw
from .input import quickreaction

class AR:

    @staticmethod
    def animation(text, delay=0.015, space=True, wbw=False):
        return animation(text, delay, space, wbw)

    @staticmethod
    def draw(title="Default Title", *texts, delay=0.015, wbw=False):
        return _draw(title, *texts, delay=delay, wbw=wbw)

    @staticmethod
    def quickreaction(target, timeout=1000):
        return quickreaction(target, timeout)
