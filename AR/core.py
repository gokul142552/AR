from .animations.text import animation
from .drawing import Draw
from .input import quickreaction


class AR:

    draw = Draw()

    @staticmethod
    def animation(text, delay=0.015, space=True, wbw=False):
        return animation(text, delay, space, wbw)

    @staticmethod
    def quickreaction(target, timeout=1):
        return quickreaction(target, timeout)
