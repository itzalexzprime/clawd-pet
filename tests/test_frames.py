import unittest
import xml.dom.minidom

from pet import art, brain, emotions, svg


class FrameTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.art = art.load()

    def test_eyes_come_out_of_the_pictures(self):
        self.assertEqual(self.art.squint.size[1] >= 4, True)
        self.assertGreater(self.art.wide.height, self.art.wide.width)

    def test_every_emotion_renders_with_clear_corner(self):
        for name in emotions.NAMES:
            for tick in range(emotions.TICKS):
                frame = emotions.frame(self.art, name, tick)
                self.assertEqual(frame.size, emotions.SIZE, name)
                self.assertIsNotNone(frame.getbbox(), name)
                self.assertEqual(frame.getpixel((0, frame.height - 1))[3], 0, name)

    def test_every_emotion_is_animated(self):
        for name in emotions.NAMES:
            frames = {emotions.frame(self.art, name, t).tobytes()
                      for t in range(emotions.TICKS)}
            self.assertGreaterEqual(len(frames), 3, name)

    def test_there_are_plenty_of_emotions(self):
        self.assertGreaterEqual(len(emotions.NAMES), 49)

    def test_every_brain_mode_has_a_picture(self):
        self.assertEqual(set(brain.MODES) - set(emotions.NAMES), set())

    def test_svg_is_well_formed(self):
        frames = [emotions.frame(self.art, "sleep", t) for t in range(emotions.TICKS)]
        document = xml.dom.minidom.parseString(svg.animated(frames))
        self.assertEqual(document.documentElement.tagName, "svg")


if __name__ == "__main__":
    unittest.main()
