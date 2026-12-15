AR — Animation Renderer

A Python library for terminal-based rendering and animations.

AR provides tools for creating animated text, formatted terminal interfaces, customizable progress bars, frame-based sprite animations, and keyboard reaction input.

📦 Installation

Install AR from PyPI:

pip install ar-library

Install a specific version:

pip install ar-library==2.1.0

🚀 Quick Start

import AR

# Draw a terminal interface
AR.draw.box("Hello", "Welcome to AR!")

# Display a progress bar
print(AR.draw.bar(100, 35, label="♥", ending="%"))

# Animate text
AR.animation.text("Loading...")

# Load a sprite animation
AR.animation.sprite.load("animation.json")

# Test keyboard input
result = AR.quickreaction("abc")
print(result)

✨ Features

- Text Animation: Character-by-character text animation.
- Word Animation: Word-by-word text animation.
- Terminal Drawing: Formatted terminal interfaces with Unicode borders.
- Progress Bars: Customizable terminal progress bars.
- Unicode Width Handling: Better alignment for wide terminal characters.
- Sprite Animation: Frame-based terminal animations.
- JSON Animation Loading: Load sprite animations from JSON files.
- Quick Reaction: Test keyboard input using curses.

📖 API Reference

1. Terminal Drawing

AR provides a drawing interface through "AR.draw".

Box Renderer

Use:

AR.draw.box()

Syntax:

AR.draw.box(
    title="Default Title",
    *texts,
    delay=0.015,
    wbw=False
)

Parameters:

- "title" (String): Title displayed above the content box.
- "*texts" (Strings): Content lines displayed inside the box.
- "delay" (Number): Animation delay in seconds. Default is "0.015".
- "wbw" (Boolean): Enables word-by-word animation. Default is "False".

Example:

AR.draw.box(
    "My Application",
    "Welcome!",
    "AR is running.",
    "Unicode support: ✓"
)

Change animation speed:

AR.draw.box(
    "Loading",
    "Initializing application...",
    delay=0.03
)

Enable word-by-word animation:

AR.draw.box(
    "Loading",
    "Initializing application...",
    delay=0.2,
    wbw=True
)

Rendering details:

- Uses Unicode box-drawing characters.
- Calculates display width using "wcwidth".
- Pads content to maintain consistent alignment.
- Uses the text animation engine to render content.

Progress Bar

Use:

AR.draw.bar()

Syntax:

AR.draw.bar(
    total,
    current,
    fill="━",
    empty="─",
    label="",
    ending="",
    width=10
)

Parameters:

- "total" (Number): Maximum value of the bar. Must be greater than zero.
- "current" (Number): Current progress value.
- "fill" (String): Character used for filled sections. Default is ""━"".
- "empty" (String): Character used for empty sections. Default is ""─"".
- "label" (String): Text displayed before the bar.
- "ending" (String): Text displayed after the current value.
- "width" (Integer): Number of bar sections. Default is "10".

Example:

print(
    AR.draw.bar(
        100,
        35,
        label="♥",
        ending="%"
    )
)

Output:

♥ ━━━─────── 35%

The bar automatically:

- Calculates the filled sections.
- Limits the current value to the range between zero and total.
- Changes its color according to progress.
- Returns the completed bar as a string.

Default colors:

- Red: 35% or below.
- Yellow: Above 35% and up to 60%.
- White: Above 60%.

The "fill", "empty", "label", "ending", and "width" parameters allow customization.

2. Text Animation

Text animation is available through:

AR.animation.text()

Syntax:

AR.animation.text(
    text,
    delay=0.015,
    space=True,
    wbw=False
)

Parameters:

- "text" (String): Text to animate. Required.
- "delay" (Number): Delay in seconds between animated characters or words. Default is "0.015".
- "space" (Boolean): Prints a newline after animation. Default is "True".
- "wbw" (Boolean): Enables word-by-word animation. Default is "False".

Character-by-character animation:

AR.animation.text(
    "Hello, World!",
    delay=0.05
)

Word-by-word animation:

AR.animation.text(
    "Hello, World!",
    delay=0.3,
    wbw=True
)

Prevent the ending newline:

AR.animation.text(
    "Loading...",
    space=False
)

3. Sprite Animation

AR supports frame-based terminal animations using text sprites.

Animations can be created directly in Python or loaded from JSON files.

Direct Animation

Use:

AR.animation.sprite.animate()

Syntax:

AR.animation.sprite.animate(
    cycles,
    frames,
    delays,
    hold
)

Parameters:

- "cycles" (Integer): Number of times the complete animation repeats.
- "frames" (List of strings): Text sprites representing animation frames.
- "delays" (List of numbers): Delay in seconds for each corresponding frame.
- "hold" (Integer): Number of times each frame is printed.

Example:

frames = [
    "  O  ",
    " /|\\ ",
    " / \\ "
]

delays = [
    0.1,
    0.1,
    0.1
]

AR.animation.sprite.animate(
    cycles=3,
    frames=frames,
    delays=delays,
    hold=5
)

Each frame is printed repeatedly according to "hold", with its corresponding delay.

The animation repeats according to "cycles".

The "frames" and "delays" lists must contain matching numbers of elements.

4. JSON Sprite Animation

AR can load sprite animations directly from JSON files.

This allows animations to be stored separately from the Python program.

Load an animation:

AR.animation.sprite.load("animation.json")

JSON Structure

A valid animation file follows this structure:

{
    "metadata": {
        "name": "jump",
        "cycle": 3,
        "hold": 5
    },
    "frames": [
        {
            "sprite": "  O  ",
            "delays": 0.1
        },
        {
            "sprite": " /|\\ ",
            "delays": 0.2
        },
        {
            "sprite": " / \\ ",
            "delays": 0.15
        }
    ]
}

Metadata

The metadata object contains information about the animation.

- "name" (String): Descriptive animation name. Currently not used by the loader.
- "cycle" (Integer): Number of times the animation repeats. Required.
- "hold" (Integer): Number of times each frame is printed. Optional, defaults to "5".

Frame Properties

Each object inside the "frames" list represents one animation frame.

- "sprite" (String): Text displayed for the frame. Required.
- "delays" (Number): Delay in seconds between repeated prints of the frame. Required.

Understanding hold and delays

These properties control different aspects of playback.

- "hold" determines how many times a frame is printed.
- "delays" determines how long the animation waits between those prints.

For example, with "hold" set to "5" and "delays" set to "0.2", the frame is printed five times with a 0.2-second delay between consecutive prints.

How JSON Loading Works

When "AR.animation.sprite.load()" is called:

1. The terminal is cleared.
2. The JSON file is opened and parsed.
3. Frame sprites are extracted.
4. Corresponding delays are extracted.
5. The animation cycle count is read.
6. The hold value is read, defaulting to "5" if omitted.
7. The animation engine starts playback.

Important: The JSON loader expects the "frames" list and "metadata.cycle" to exist. Each frame must contain both "sprite" and "delays".

5. Quick Reaction

AR provides a keyboard reaction function using Python's "curses" module.

Syntax:

AR.quickreaction(target, timeout=1)

Parameters:

- "target" (String): Expected sequence of characters. Required.
- "timeout" (Number): Timeout in seconds for each expected character. Default is "1".

Return values:

- "True": The entered sequence matches the target.
- "False": The input timed out or did not match.

Example:

result = AR.quickreaction("abc", timeout=3)

if result:
    print("Correct sequence!")
else:
    print("Incorrect sequence or timeout!")

The function waits for the expected characters in order.

For example, if the target is ""abc"", the user must enter "a", then "b", then "c".

The timeout is applied separately to each expected character.

Platform Compatibility

Quick Reaction relies on Python's "curses" module.

It is available in many Unix-like environments, including Linux and Termux.

Standard Windows Python installations may require an additional "windows-curses" dependency.

📜 License

AR is distributed under the MIT License.

You are free to use, modify, distribute, and incorporate this library into your own projects, subject to the license terms.

See the "LICENSE" file for the complete license.

👑 Credits

AR — Animation Renderer

Created by DevilsKing.

If you use AR in a project, feel free to mention or credit the library and its creator.

PyPI: https://pypi.org/project/ar-library/

GitHub: https://github.com/gokul142552/AR

---

AR — Animation Renderer. Bringing animation to the terminal.
