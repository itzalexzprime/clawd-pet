# Desktop Pet

A little pixel friend that lives on top of your Windows desktop, with 50 animated emotions.

![All emotions](preview.gif)

## Install

Download the latest `DesktopPet-Setup` file from the Releases page and run it.
The installer is not code-signed, so Windows SmartScreen may warn you: **More info > Run anyway**.

## Play

| Do this | It does this |
|---|---|
| Click | hops; keep clicking and it gets angry |
| Double-click | gets excited |
| Rub the mouse over it | love |
| Drag and hold | scared after 2.5 s, panic after 6 s |
| Throw | flies, bounces, gets dizzy |
| Right-click | food, coffee, ball, chase, coding, every emotion, size |
| Right-click > New friend | another pet (up to 30); they greet each other |

## Coding buddies

While the Claude desktop app, the ChatGPT app or a terminal window is open, the pets pull out
their laptops much more often. They only check program names and window types, never what is
in them, and nothing is sent anywhere.

## Develop

Needs Python 3.11+ and Pillow. Run `main.pyw`.

- Tests: `python -m unittest`
- Animated SVG of every emotion: `python export_svg.py` (see `svg/gallery.html`)
- Installer: `pip install pyinstaller`, install Inno Setup 6, then `.\build.ps1`

## About the art

This is an unofficial, non-commercial fan project. It is not affiliated with or endorsed by
the owner of the original character. The pictures in `assets/`, and the art derived from
them, belong to their respective owners.
