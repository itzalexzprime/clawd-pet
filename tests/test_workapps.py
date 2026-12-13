import random
import unittest

from pet import brain, winapi, workapps


def share_of_coding(coding, rounds=4000):
    rng = random.Random(7)
    done = brain.State(mode="idle", t=brain.DURATION["idle"])
    picks = [brain.tick(done, 0.01, rng, coding).mode for _ in range(rounds)]
    return picks.count("code") / rounds


class CodingAppTests(unittest.TestCase):
    def test_coding_apps_and_terminals_are_recognised(self):
        for exe, window_class in (("claude.exe", "Chrome_WidgetWin_1"),
                                  ("ChatGPT.exe", "Chrome_WidgetWin_1"),
                                  ("WindowsTerminal.exe", "CASCADIA_HOSTING_WINDOW_CLASS"),
                                  ("conhost.exe", "ConsoleWindowClass"),
                                  ("mintty.exe", "mintty")):
            self.assertTrue(workapps.any_coding([(exe, window_class)]), exe)

    def test_other_windows_are_not(self):
        others = [("chrome.exe", "Chrome_WidgetWin_1"), ("explorer.exe", "CabinetWClass")]
        self.assertFalse(workapps.any_coding(others))
        self.assertFalse(workapps.any_coding([]))

    def test_pets_code_much_more_while_one_is_open(self):
        self.assertLess(share_of_coding(False), 0.10)
        self.assertGreater(share_of_coding(True), 0.30)

    def test_real_window_list_can_be_read(self):
        for exe, window_class in winapi.visible_windows():
            self.assertIsInstance(exe, str)
            self.assertIsInstance(window_class, str)


if __name__ == "__main__":
    unittest.main()
