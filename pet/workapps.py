"""Notices whether a coding app is open, so the pets can join in.

Only program names and window types are looked at: no titles, no contents,
and nothing leaves the computer.
"""
from . import winapi

APPS = ("claude.exe", "chatgpt.exe", "windowsterminal.exe", "wezterm-gui.exe", "alacritty.exe")
TERMINAL_WINDOWS = ("ConsoleWindowClass", "CASCADIA_HOSTING_WINDOW_CLASS", "mintty")


def any_coding(windows):
    """windows: (program name, window class) pairs."""
    return any(exe.lower() in APPS or window_class in TERMINAL_WINDOWS
               for exe, window_class in windows)


def coding_app_open():
    try:
        return any_coding(winapi.visible_windows())
    except OSError:
        return False  # not knowing only means the usual habits
