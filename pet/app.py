"""One pet: its brain, pictures, window and toy."""
import math
import random
import time
import tkinter as tk
from dataclasses import replace

from . import brain, emotions, motion, screen, speech, toys, winapi
from .controls import Controls
from .paths import NAME

STEP_SECONDS = 0.17
BUBBLE_SECONDS = 2.5
HOPS = ("surprised", "excited")


class Pet:
    def __init__(self, pack, state):
        self.pack, self.state, self.rng = pack, state, random.Random()
        self.root = tk.Toplevel(pack.root)
        self.root.title(NAME)
        screen.make_transparent(self.root)
        left, top, right, _ = winapi.work_area(0, 0)
        spread = (right - left) * 0.35 if pack.pets else 0
        self.body = motion.Body((left + right) / 2 + self.rng.uniform(-spread, spread), top + 200)
        self.facing, self.toy = self.rng.choice((-1, 1)), None
        self.preview = None          # (emotion, until) picked from the menu
        self.bubble, self.bubble_until, self.seen_mode = "", 0.0, None
        self.greeted = 0.0
        self.canvas = screen.surface(self.root, 1, 1)
        self.sprite = self.canvas.create_image(0, 0, anchor="nw")
        self.fit()
        self.controls = Controls(self)
        self.last = time.monotonic()
        self.say("hi!")

    @property
    def scale(self):
        return self.pack.scale

    # ----- requests from the mouse and menu -----
    def fit(self):
        width, height = screen.pixel_size(emotions.SIZE, self.scale)
        bubble_width, self.headroom = speech.measure(self.root)
        # Wide enough that a bubble can slide sideways away from a screen edge.
        self.size = (max(width, 2 * bubble_width), height + self.headroom)
        self.canvas.configure(width=self.size[0], height=self.size[1])
        self.canvas.coords(self.sprite, (self.size[0] - width) // 2, self.headroom)

    def say(self, text, seconds=BUBBLE_SECONDS):
        self.bubble, self.bubble_until = text, time.monotonic() + seconds

    def react(self, state, hop=False):
        self.state, self.seen_mode = state, None
        if hop and state.mode in HOPS and motion.grounded(self.body, self.bounds()):
            self.body = replace(self.body, y=self.body.y - 1, vy=-480)

    def show(self, name):
        """Plays any emotion on request, even ones the pet rarely picks."""
        if name in brain.DURATION or name == "sleep":
            self.react(brain.act(self.state, name))
        else:
            self.react(brain.act(self.state, "idle"))
        self.preview = (name, time.monotonic() + 5) if name not in brain.DURATION else None

    def do(self, action):
        self.preview = None
        if action in ("feed", "ball"):
            self.spawn("cookie" if action == "feed" else "ball")
            return
        self.react(brain.act(self.state, action))

    def spawn(self, kind):
        if self.toy:
            self.toy.destroy()
        bounds = self.bounds()
        x = self.body.x + self.rng.choice((-1, 1)) * self.rng.uniform(150, 350)
        x = min(max(x, bounds.left), bounds.right)
        self.toy = toys.Toy(self.root, kind, x, self.body.y - 260, self.scale)
        self.react(brain.act(self.state, "excited"))

    def grab(self):
        self.preview = None
        self.react(brain.grab(self.state))

    def drop(self, vx, vy):
        self.body = replace(self.body, vx=vx, vy=vy)
        self.react(brain.release(self.state, math.hypot(vx, vy)))

    def report(self):
        s = self.state
        self.say(speech.REPORT.format(s.fullness, s.energy, s.happiness), 5)

    def destroy(self):
        if self.toy:
            self.toy.destroy()
        self.root.destroy()

    def raise_windows(self):
        for window in [self.root] + ([self.toy.window] if self.toy else []):
            window.attributes("-topmost", True)
            window.lift()

    # ----- every frame -----
    def bounds(self):
        left, top, right, bottom = winapi.work_area(self.body.x, self.body.y - 10)
        half = 22 * self.scale
        return motion.Bounds(left + half, top, right - half, bottom)

    def _walk(self, dt, bounds):
        speed = brain.speed(self.state.mode) * self.scale / 3
        if not speed or not motion.grounded(self.body, bounds):
            return
        if self.state.mode == "chase" and not self.toy:
            gap = self.root.winfo_pointerx() - self.body.x
            if abs(gap) < 30:
                self.react(brain.act(self.state, "joy"), hop=True)
                return
            self.facing = 1 if gap > 0 else -1
        x = self.body.x + self.facing * speed * dt
        if not bounds.left < x < bounds.right:
            self.facing = -self.facing
        self.body = replace(self.body, x=min(max(x, bounds.left), bounds.right))

    def _play(self, dt, bounds):
        if not self.toy:
            return
        if not self.toy.update(dt, bounds):
            self.toy.destroy()
            self.toy = None
            return
        if self.state.mode in brain.BUSY or not motion.grounded(self.body, bounds):
            return
        gap = self.toy.body.x - self.body.x
        low = self.toy.body.y > bounds.floor - 60
        if abs(gap) < 30 * self.scale / 2 and low:
            if self.toy.kind == "cookie":
                self.toy.destroy()
                self.toy = None
                self.react(brain.act(self.state, "eat"))
            else:
                self.toy.kick(self.facing * self.rng.uniform(400, 800), -self.rng.uniform(600, 1000))
                self.react(brain.act(self.state, "excited"))
        elif self.state.mode not in ("chase", "excited"):
            self.react(brain.act(self.state, "chase"))
        elif self.state.mode == "chase":
            self.facing = 1 if gap > 0 else -1

    def _think(self, dt, bounds):
        self.state = brain.tick(self.state, dt, self.rng, self.pack.coding)
        airborne = not motion.grounded(self.body, bounds)
        if not self.controls.dragging and airborne:
            self.body, impact = motion.step(self.body, dt, bounds)
            if impact and self.state.mode == "fall":
                self.state = brain.landed(self.state, impact)
        elif self.state.mode == "fall":
            self.state = brain.landed(self.state, 0)
        if self.state.mode != self.seen_mode:
            self.seen_mode = self.state.mode
            lines = speech.LINES.get(self.state.mode)
            if lines:
                self.say(self.rng.choice(lines))

    def _picture(self, now):
        name = self.state.mode
        if self.preview and now < self.preview[1] and name == "idle":
            name = self.preview[0]
        gap = self.root.winfo_pointerx() - self.body.x
        look = 0 if name not in ("idle", "sit") or abs(gap) < 80 else (2 if gap > 0 else -2)
        key = (self.scale, name, int(now / STEP_SECONDS) % emotions.TICKS, self.facing, look)
        if key not in self.pack.cache:
            grid = emotions.frame(self.pack.art, name, key[2], self.facing, look)
            self.pack.cache[key] = screen.photo(grid, self.scale)
        return self.pack.cache[key]

    def _draw(self, now):
        self.canvas.itemconfigure(self.sprite, image=self._picture(now))
        x = int(self.body.x - self.size[0] / 2)
        y = int(self.body.y - self.size[1])
        self.canvas.delete("bubble")
        if now < self.bubble_until:
            left, _, right, _ = winapi.work_area(self.body.x, self.body.y - 10)
            speech.draw_bubble(self.canvas, self.size[0] / 2, self.headroom + 4, self.bubble,
                               left - x, right - x)
        self.root.geometry(f"{self.size[0]}x{self.size[1]}+{x}+{y}")

    def frame(self, now):
        dt, self.last = min(now - self.last, 0.05), now
        bounds = self.bounds()
        self.controls.update()
        self._think(dt, bounds)
        if not self.controls.dragging:
            self._walk(dt, bounds)
        self._play(dt, bounds)
        self._draw(now)
