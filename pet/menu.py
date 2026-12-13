"""The right-click menu."""
import tkinter as tk

from .emotions import NAMES

ACTIONS = (
    ("Feed a cookie", "feed"), ("Give coffee", "drink"), ("Play ball", "ball"),
    ("Chase my mouse", "chase"), (None, None), ("Code together", "code"),
    ("Read a book", "read"), ("Play a game", "game"), ("Search something", "search"),
    (None, None), ("Dance", "dance"), ("Sing", "sing"), ("Party!", "party"),
    ("Wave", "wave"), ("Sunglasses", "cool"), (None, None), ("Go to sleep (click to wake)", "sleep"),
)
SIZES = (("Small", 2), ("Medium", 3), ("Large", 4))


def build(root, app):
    menu = tk.Menu(root, tearoff=False)
    menu.add_command(label="New friend", command=lambda: app.pack.add())
    menu.add_command(label="Say goodbye to this one",
                     command=lambda: app.root.after(1, app.pack.remove, app))
    menu.add_separator()
    for label, action in ACTIONS:
        if label is None:
            menu.add_separator()
        else:
            menu.add_command(label=label, command=lambda a=action: app.do(a))
    feelings = tk.Menu(menu, tearoff=False)
    for index, name in enumerate(NAMES):
        feelings.add_command(label=name.title(), command=lambda n=name: app.show(n),
                             columnbreak=index > 0 and index % 17 == 0)
    menu.add_cascade(label="All emotions", menu=feelings)
    sizes = tk.Menu(menu, tearoff=False)
    for label, scale in SIZES:
        sizes.add_command(label=label, command=lambda s=scale: app.pack.resize(s))
    menu.add_cascade(label="Size", menu=sizes)
    menu.add_command(label="How are you?", command=app.report)
    menu.add_separator()
    menu.add_command(label="Quit all", command=app.pack.quit)
    return menu
