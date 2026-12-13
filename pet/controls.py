"""Mouse handling: click, drag, throw, pet by rubbing, right-click menu."""
import math
import time

from . import brain, menu, motion

DRAG_DISTANCE = 6
HOLD_SECONDS = 0.35
RUB_REVERSALS = 4
RUB_WINDOW = 1.5
THROW_WINDOW = 0.12


class Controls:
    def __init__(self, app):
        self.app = app
        self.press = None            # (time, mouse_x, mouse_y, offset_x, offset_y)
        self.dragging = False
        self.double = False
        self.samples = []
        self.last_x, self.direction, self.reversals = 0, 0, []
        self.menu = menu.build(app.root, app)
        for event, handler in (("<ButtonPress-1>", self.on_press), ("<ButtonRelease-1>", self.on_release),
                               ("<Double-Button-1>", self.on_double), ("<Motion>", self.on_rub),
                               ("<Button-3>", self.on_menu)):
            app.canvas.bind(event, handler)

    def on_press(self, event):
        body = self.app.body
        self.press = (time.monotonic(), event.x_root, event.y_root,
                      body.x - event.x_root, body.y - event.y_root)
        self.samples = []

    def update(self):
        """Called every frame: starts a drag and keeps the pet under the mouse."""
        if not self.press:
            return
        now = time.monotonic()
        x, y = self.app.root.winfo_pointerx(), self.app.root.winfo_pointery()
        started, start_x, start_y, offset_x, offset_y = self.press
        moved = math.hypot(x - start_x, y - start_y) > DRAG_DISTANCE
        if not self.dragging and (moved or now - started > HOLD_SECONDS):
            self.dragging = True
            self.app.grab()
        if self.dragging:
            self.app.body = motion.Body(x + offset_x, y + offset_y)
            self.samples = [s for s in self.samples if now - s[0] <= THROW_WINDOW]
            self.samples.append((now, x, y))

    def on_release(self, _event):
        if not self.press:
            return
        if self.dragging:
            vx, vy = motion.throw_velocity(self.samples)
            self.app.drop(vx, vy)
        elif not self.double:
            self.app.react(brain.poke(self.app.state), hop=True)
        self.press, self.dragging, self.double = None, False, False

    def on_double(self, event):
        self.on_press(event)
        self.double = True
        self.app.react(brain.act(self.app.state, "excited"), hop=True)

    def on_rub(self, event):
        if self.press:
            return
        step = event.x - self.last_x
        self.last_x = event.x
        direction = (step > 0) - (step < 0)
        if direction and direction != self.direction:
            now = time.monotonic()
            self.reversals = [t for t in self.reversals if now - t < RUB_WINDOW] + [now]
            self.direction = direction
        if len(self.reversals) >= RUB_REVERSALS:
            self.reversals = []
            if self.app.state.mode != "love":
                self.app.react(brain.stroke(self.app.state))

    def on_menu(self, event):
        self.app.pack.menu_open = True
        try:
            self.menu.tk_popup(event.x_root, event.y_root)
        finally:
            if self.menu.winfo_exists():
                self.menu.grab_release()
            self.app.pack.menu_open = False
