import curses

def quickreaction(target, timeout=1000):
    def _run(screen):
        screen.timeout(int(timeout * 1000))
        screen.refresh()
        ans = ""

        for letter in target:
            screen.addstr(f"press {letter}")
            key = screen.getch()

            if key == -1:
                return False

            ans += chr(key)

        return ans == target

    return curses.wrapper(_run)
