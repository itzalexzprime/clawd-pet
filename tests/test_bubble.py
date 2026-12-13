import time
import tkinter as tk
import unittest
from types import SimpleNamespace

from pet import art, brain, motion, speech, winapi
from pet.app import Pet


class BubbleFitsTests(unittest.TestCase):
    """Every line the pet can say must be fully inside its window and the screen."""

    @classmethod
    def setUpClass(cls):
        winapi.make_dpi_aware()
        cls.root = tk.Tk()
        cls.root.withdraw()
        cls.pack = SimpleNamespace(root=cls.root, art=art.load(), cache={}, pets=[],
                                   scale=3, menu_open=False, coding=False,
                                   add=None, remove=None, resize=None, quit=None)

    @classmethod
    def tearDownClass(cls):
        cls.root.destroy()

    def texts(self, pet):
        pet.state = brain.State(fullness=100, energy=100, happiness=100)
        pet.report()
        return [pet.bubble] + [line for lines in speech.LINES.values() for line in lines]

    def test_no_bubble_is_cut_off_at_any_size_or_position(self):
        left, _, right, floor = winapi.work_area(0, 0)
        for scale in (2, 3, 4):
            self.pack.scale, self.pack.cache = scale, {}
            pet = Pet(self.pack, brain.State())
            half = 22 * scale
            for x in (left + half, (left + right) / 2, right - half):
                pet.body = motion.Body(x, floor)
                for text in self.texts(pet):
                    pet.say(text)
                    pet._draw(time.monotonic())
                    box = pet.canvas.bbox("bubble")
                    where = (scale, x, text, box, pet.size)
                    self.assertTrue(0 <= box[0] and box[2] <= pet.size[0], where)
                    self.assertGreaterEqual(box[1], 0, where)
                    window_x = int(x - pet.size[0] / 2)
                    self.assertGreaterEqual(window_x + box[0], left, where)
                    self.assertLessEqual(window_x + box[2], right, where)
            pet.destroy()


if __name__ == "__main__":
    unittest.main()
