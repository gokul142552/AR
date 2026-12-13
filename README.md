AR

AR — Animation Renderer

A Python library for terminal-based rendering and animations.

Installation

pip install ar-library

Quick Start

import AR

AR.draw("Hello", "Welcome to AR!")

AR.animation.text("Loading...")

AR.animation.sprite.load("animation.json")

Features

- Text Animation — Character-by-character text animation.
- Word Animation — Word-by-word text animation.
- Terminal Drawing — Draw formatted terminal interfaces.
- Sprite Animation — Render frame-based terminal animations.
- JSON Animation Loading — Load sprite animations from JSON files.
- Quick Reaction — Test keyboard reaction input using curses.

API Reference

Drawing

AR.draw(
    "My Application",
    "Welcome!",
    "AR is running."
)

Text Animation

AR.animation.text(
    "Hello, World!",
    delay=0.015,
    space=True,
    wbw=False
)

Sprite Animation

AR.animation.sprite.load("animation.json")

You can also run animations directly using:

AR.animation.sprite.animate(
    cycles=3,
    frames=frames,
    delays=delays,
    hold=5
)

Quick Reaction

AR.quickreaction("abc", timeout=1000)

Requirements

- Python 3.9+
- wcwidth

Project Structure

AR/
├── __init__.py
├── core.py
├── drawing.py
├── input.py
├── utils.py
└── animations/
    ├── __init__.py
    ├── text.py
    └── sprite.py

License

See the LICENSE file for licensing information.

---

AR — Animation Renderer
