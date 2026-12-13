import random
import unittest

from pet import brain, motion

BOUNDS = motion.Bounds(0, 0, 1000, 800)


def run(state, seconds, seed=1):
    rng = random.Random(seed)
    for _ in range(int(seconds * 20)):
        state = brain.tick(state, 0.05, rng)
    return state


class HoldingTests(unittest.TestCase):
    def test_long_hold_gets_scared_then_panics(self):
        held = brain.grab(brain.State())
        self.assertEqual(held.mode, "held")
        self.assertEqual(run(held, 3).mode, "scared")
        self.assertEqual(run(held, 8).mode, "panic")

    def test_release_after_panic_ends_in_tears(self):
        fallen = brain.release(run(brain.grab(brain.State()), 8), speed=0)
        self.assertEqual(fallen.mode, "fall")
        self.assertEqual(brain.landed(fallen, impact=3000).mode, "cry")

    def test_hard_impact_makes_dizzy(self):
        fallen = brain.release(brain.grab(brain.State()), speed=2500)
        self.assertEqual(brain.landed(fallen, impact=2600).mode, "dizzy")

    def test_actions_are_ignored_while_held(self):
        held = brain.grab(brain.State())
        self.assertEqual(brain.act(held, "dance").mode, "held")


class MoodTests(unittest.TestCase):
    def test_repeated_pokes_make_angry(self):
        state = brain.State()
        for _ in range(5):
            state = brain.poke(state)
        self.assertEqual(state.mode, "angry")

    def test_petting_raises_happiness(self):
        state = brain.stroke(brain.State(happiness=40))
        self.assertEqual(state.mode, "love")
        self.assertGreater(state.happiness, 40)

    def test_eating_and_coding(self):
        self.assertGreater(brain.act(brain.State(fullness=20), "eat").fullness, 20)
        self.assertEqual(brain.act(brain.State(), "code").mode, "code")

    def test_exhaustion_leads_to_sleep_and_rest_recovers(self):
        asleep = run(brain.State(energy=3), 6)
        self.assertEqual(asleep.mode, "sleep")
        self.assertGreater(run(asleep, 10).energy, asleep.energy)

    def test_nap_lasts_even_when_rested(self):
        napping = brain.act(brain.State(energy=100), "sleep")
        self.assertEqual(run(napping, 10).mode, "sleep")

    def test_click_wakes_sleeper(self):
        self.assertEqual(brain.poke(brain.State(mode="sleep")).mode, "surprised")

    def test_stats_stay_in_range_and_state_is_immutable(self):
        start = brain.State()
        later = run(start, 600)
        for value in (later.fullness, later.energy, later.happiness):
            self.assertTrue(0 <= value <= 100)
        self.assertEqual(start, brain.State())


class ChoiceTests(unittest.TestCase):
    def test_every_mode_eventually_ends(self):
        for mode in brain.DURATION:
            later = run(brain.State(mode=mode), brain.DURATION[mode] + 0.2)
            self.assertLess(later.t, 1, mode)

    def test_hard_throw_makes_dizzy_even_on_soft_impact(self):
        thrown = brain.release(brain.grab(brain.State()), speed=2500)
        self.assertEqual(brain.landed(thrown, impact=100).mode, "dizzy")


class MotionTests(unittest.TestCase):
    def test_falls_to_floor_and_reports_impact(self):
        body, impact = motion.Body(500, 100), 0
        for _ in range(200):
            body, hit = motion.step(body, 0.03, BOUNDS)
            impact = impact or hit
        self.assertEqual(body.y, 800)
        self.assertGreater(impact, 500)

    def test_bounces_off_wall(self):
        body, _ = motion.step(motion.Body(995, 800, vx=900), 0.03, BOUNDS)
        self.assertEqual(body.x, 1000)
        self.assertLess(body.vx, 0)

    def test_throw_velocity_is_capped(self):
        vx, vy = motion.throw_velocity([(0.0, 0, 0), (0.01, 900, 0)])
        self.assertEqual((vx, vy), (motion.MAX_THROW, 0))


if __name__ == "__main__":
    unittest.main()
