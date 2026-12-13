"""Every pet on screen: adding, removing, the shared clock and greetings."""
import time
import tkinter as tk

from . import art, brain, social, store, workapps
from .app import Pet

FRAME_MS = 30
TOPMOST_SECONDS = 2.0
GREET_PAUSE = 25.0
MAX_PETS = 30
APP_CHECK_SECONDS = 5.0


class Pack:
    def __init__(self):
        saved = store.load(old_path=store.OLD_PATH)
        self.root = tk.Tk()
        self.root.withdraw()                     # each pet has its own window
        self.art, self.cache, self.pets = art.load(), {}, []
        self.scale, self.menu_open = saved["scale"], False
        self.last_topmost = time.monotonic()
        self.coding, self.last_app_check = False, 0.0
        first = brain.State(fullness=saved["fullness"], energy=saved["energy"],
                            happiness=saved["happiness"])
        self.add(first)
        for _ in range(saved["count"] - 1):
            self.add()

    def add(self, state=None):
        if len(self.pets) >= MAX_PETS:
            if self.pets:
                self.pets[0].say("it's crowded!")
            return
        self.pets.append(Pet(self, state or brain.State()))

    def remove(self, pet):
        if len(self.pets) == 1:
            self.quit()
            return
        self.pets.remove(pet)
        pet.destroy()

    def resize(self, scale):
        self.scale, self.cache = scale, {}
        for pet in self.pets:
            pet.fit()

    def save(self):
        s = self.pets[0].state
        store.save({"fullness": s.fullness, "energy": s.energy, "happiness": s.happiness,
                    "scale": self.scale, "count": len(self.pets)})

    def quit(self):
        self.save()
        self.pets = []
        self.root.destroy()

    def _greet(self, now):
        ready = [p for p in self.pets
                 if now - p.greeted > GREET_PAUSE and not p.controls.dragging]
        seen = [social.Seen(p.body.x, p.body.y, p.state.mode) for p in ready]
        for first, second in social.greetings(seen, 50 * self.scale):
            a, b = ready[first], ready[second]
            a.greeted = b.greeted = now
            a.react(brain.act(a.state, "wave"))
            b.react(brain.act(b.state, "love"))

    def frame(self):
        now = time.monotonic()
        if now - self.last_app_check > APP_CHECK_SECONDS:
            self.last_app_check, self.coding = now, workapps.coding_app_open()
        for pet in list(self.pets):
            pet.frame(now)
        self._greet(now)
        if now - self.last_topmost > TOPMOST_SECONDS and not self.menu_open:
            self.last_topmost = now
            for pet in self.pets:
                pet.raise_windows()

    def loop(self):
        self.frame()
        if self.pets:
            self.root.after(FRAME_MS, self.loop)

    def run(self):
        self.loop()
        self.root.mainloop()
