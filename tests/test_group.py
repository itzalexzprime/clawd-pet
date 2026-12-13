import tempfile
import unittest
from pathlib import Path

from pet import social, store


class GreetingTests(unittest.TestCase):
    def test_two_calm_pets_close_together_greet_once(self):
        pets = [social.Seen(100, 500, "idle"), social.Seen(150, 500, "walk")]
        self.assertEqual(social.greetings(pets, 80), [(0, 1)])

    def test_far_apart_or_busy_pets_do_not(self):
        far = [social.Seen(100, 500, "idle"), social.Seen(900, 500, "idle")]
        busy = [social.Seen(100, 500, "scared"), social.Seen(120, 500, "idle")]
        self.assertEqual(social.greetings(far, 80) + social.greetings(busy, 80), [])

    def test_each_pet_joins_only_one_greeting(self):
        crowd = [social.Seen(100 + i * 10, 500, "idle") for i in range(5)]
        pairs = social.greetings(crowd, 80)
        members = [index for pair in pairs for index in pair]
        self.assertEqual(len(members), len(set(members)))


class SavedCountTests(unittest.TestCase):
    def test_number_of_pets_is_saved_and_checked(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "new" / "state.json"
            store.save({"count": 4}, path)
            self.assertEqual(store.load(path)["count"], 4)
            store.save({"count": 9999}, path)
            self.assertEqual(store.load(path)["count"], 1)




class RenameTests(unittest.TestCase):
    def test_settings_saved_under_the_old_name_are_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            old, new = Path(folder) / "old.json", Path(folder) / "new.json"
            store.save({"count": 5}, old)
            self.assertEqual(store.load(new, old)["count"], 5)
            store.save({"count": 2}, new)
            self.assertEqual(store.load(new, old)["count"], 2)


if __name__ == "__main__":
    unittest.main()
