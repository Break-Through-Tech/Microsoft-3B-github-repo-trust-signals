"""Keyboard sections and paging over one shared assessment result."""

from collections.abc import Callable
import os
import shutil
import subprocess
import sys
import textwrap
from typing import Any

from gh_signals.render import render_section, render_summary

SECTIONS = [
    ("Summary", None),
    ("Score", "score"),
    ("Activity", "activity"),
    ("Sources", "sources"),
    ("Findings", "findings"),
    ("Methodology", "methodology"),
]


def read_key() -> str:
    """Read a key, restoring the POSIX terminal even after an exception."""
    if os.name == "nt":
        import msvcrt

        key = msvcrt.getwch()
        if key in ("\x00", "\xe0"):
            msvcrt.getwch()
            return ""
        return key
    import termios
    import tty

    descriptor = sys.stdin.fileno()
    previous = termios.tcgetattr(descriptor)
    try:
        tty.setraw(descriptor)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(descriptor, termios.TCSADRAIN, previous)


def wrapped_lines(text: str, width: int) -> list[str]:
    """Wrap before paginating, so long citations remain reachable."""
    result = []
    for line in text.splitlines():
        if "https://" in line:
            prefix, url = line.split("https://", 1)
            target = "https://" + url.strip()
            if target.startswith("https://github.com/") and all(ord(c) >= 33 and ord(c) != 127 for c in target):
                label = (prefix.strip() or "Open citation").rstrip(":")
                result.append(f"\033]8;;{target}\033\\{label}\033]8;;\033\\")
                continue
        indent = line[: len(line) - len(line.lstrip())]
        result.extend(textwrap.wrap(line, width=width, subsequent_indent=indent) or [""])
    return result


def run_tui(
    initial: dict[str, Any],
    lookup: Callable[[str], dict[str, Any]],
    command: Callable[[str], str],
    section: str | None = None,
) -> None:
    """Browse sections and assess another repository without restarting."""
    result = initial
    index = next((i for i, (_, key) in enumerate(SECTIONS) if key == section), 0)
    page = 0
    message = ""
    try:
        while True:
            columns, rows = shutil.get_terminal_size((100, 30))
            width = max(24, min(columns - 2, 110))
            menu = "  ".join(
                f"{i + 1} {'[' + name + ']' if i == index else name}" for i, (name, _) in enumerate(SECTIONS)
            )
            menu_lines = wrapped_lines(menu, width)
            size = max(3, rows - len(menu_lines) - 12)
            name, selected = SECTIONS[index]
            text = render_section(result, selected) if selected else render_summary(result, command(result["repo"]))
            lines = wrapped_lines(text, width)
            count = max(1, (len(lines) + size - 1) // size)
            page = min(page, count - 1)
            if os.name == "nt":
                subprocess.run(["cmd", "/c", "cls"], check=False)
            else:
                print("\033[2J\033[H", end="")
            print("=" * width)
            print(textwrap.shorten(f"REPOSITORY ASSESSMENT  |  {result['repo']}", width=width, placeholder="..."))
            print("=" * width)
            print("\n".join(menu_lines))
            print("-" * width)
            visible = lines[page * size : (page + 1) * size]
            print("\n".join(visible))
            print("\n" * max(0, size - len(visible)), end="")
            print("-" * width)
            print(f"{name} | Page {page + 1}/{count}")
            print("1-6 section | N/Space next | P back | R another repo | Q quit")
            if message:
                print(message)
                message = ""
            key = read_key().lower()
            if key in {"q", "\x03", "\x04"}:
                break
            if key and key in "123456":
                index, page = int(key) - 1, 0
            elif key in {"n", " "}:
                page = min(page + 1, count - 1)
            elif key == "p":
                page = max(0, page - 1)
            elif key == "r":
                entered = input("\nRepository (OWNER/REPO or URL; blank keeps current): ").strip()
                if entered:
                    try:
                        result = lookup(entered)
                        index, page = 0, 0
                    except (ValueError, RuntimeError) as error:
                        message = str(error)
    except (KeyboardInterrupt, EOFError):
        pass
    print("\nAssessment closed.")
