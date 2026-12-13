"""The cookie and the ball: little objects with their own windows."""
import tkinter as tk

from . import motion, screen
from .icons import ICONS

LIFETIME = {"cookie": 25.0, "ball": 30.0}


class Toy:
    def __init__(self, root, kind, x, y, scale):
        self.kind, self.age = kind, 0.0
        self.body = motion.Body(x, y)
        self.window = tk.Toplevel(root)
        screen.make_transparent(self.window)
        self.size = screen.pixel_size(ICONS[kind].size, scale)
        self.canvas = screen.surface(self.window, *self.size)
        self.picture = screen.photo(ICONS[kind], scale)
        self.canvas.create_image(0, 0, anchor="nw", image=self.picture)
        if kind == "ball":
            self.canvas.bind("<Button-1>", self._flick)
        self._place()

    def _flick(self, event):
        direction = -1 if event.x > self.size[0] / 2 else 1
        self.kick(direction * 700, -900)

    def kick(self, vx, vy):
        self.body = motion.Body(self.body.x, self.body.y - 1, vx, vy)

    def update(self, dt, bounds):
        """Moves the toy; returns False once it has expired."""
        self.age += dt
        self.body, _ = motion.step(self.body, dt, bounds)
        self._place()
        return self.age < LIFETIME[self.kind]

    def _place(self):
        x = int(self.body.x - self.size[0] / 2)
        y = int(self.body.y - self.size[1])
        self.window.geometry(f"+{x}+{y}")

    def destroy(self):
        self.window.destroy()
