"""Moods and behaviour, with no window code. Every function returns a new State."""
from dataclasses import dataclass, replace

SCARED_AFTER = 2.5
PANIC_AFTER = 6.0
HARD_LANDING = 2300
HARD_THROW = 1700
SHORTEST_NAP = 30
CODING_WEIGHT = 70            # how keen on code while a coding app is open
POKE_WINDOW = 3.0

GRIPPED = ("held", "scared", "panic")
BUSY = GRIPPED + ("fall",)

# Seconds each mode lasts before the pet picks something else.
DURATION = {
    "idle": 4, "walk": 6, "run": 3, "sit": 7, "happy": 3, "joy": 3, "love": 3.5,
    "excited": 3, "proud": 3, "cool": 6, "shy": 4, "wave": 2.5, "curious": 4,
    "thinking": 5, "bored": 6, "suspicious": 4, "sad": 5, "cry": 5, "angry": 5,
    "surprised": 1.5, "dizzy": 4, "sick": 2, "hungry": 5, "eat": 5, "drink": 7,
    "search": 6, "code": 15, "dance": 8, "sleepy": 2.5, "chase": 9,
    "laugh": 3, "wink": 2, "confused": 4, "nervous": 4, "determined": 4,
    "mischief": 4, "relaxed": 7, "cold": 4, "hot": 4, "party": 6, "sing": 6,
    "read": 12, "game": 12, "idea": 3, "rage": 4,
}
MODES = tuple(DURATION) + ("sleep",) + BUSY
WALK_SPEED = {"walk": 55, "run": 170, "chase": 190}


@dataclass(frozen=True)
class State:
    mode: str = "idle"
    t: float = 0.0              # seconds in the current mode or grip
    fullness: float = 70.0
    energy: float = 80.0
    happiness: float = 70.0
    pokes: int = 0
    since_poke: float = 99.0
    grip: float = 0.0           # how long the last hold lasted
    thrown: bool = False


def _clamp(value):
    return max(0.0, min(100.0, value))


def _enter(state, mode, **changes):
    changes = {k: _clamp(v) if k in ("fullness", "energy", "happiness") else v
               for k, v in changes.items()}
    return replace(state, mode=mode, t=0.0, **changes)


def speed(mode):
    return WALK_SPEED.get(mode, 0)


def _choose(state, rng, coding):
    if state.fullness < 25 and state.mode != "hungry" and rng.random() < 0.5:
        return "hungry"
    if state.happiness < 25:
        return rng.choice(("sad", "bored", "sit"))
    options = {
        "walk": 30, "idle": 14, "sit": 8, "code": 8, "search": 5, "drink": 5,
        "thinking": 4, "curious": 4, "dance": 4, "run": 3, "wave": 3, "cool": 2,
        "happy": 3, "shy": 2, "suspicious": 2, "bored": 2, "sick": 1, "proud": 2,
        "laugh": 2, "wink": 3, "confused": 2, "nervous": 1, "determined": 2,
        "mischief": 2, "relaxed": 3, "cold": 1, "hot": 1, "party": 2, "sing": 3,
        "read": 4, "game": 4, "idea": 2, "rage": 1,
    }
    if coding:
        options["code"] = CODING_WEIGHT
    if state.mode in options and state.mode != "walk":
        options.pop(state.mode)
    return rng.choices(tuple(options), tuple(options.values()))[0]


def tick(state, dt, rng, coding=False):
    asleep = state.mode == "sleep"
    state = replace(
        state,
        t=state.t + dt,
        since_poke=state.since_poke + dt,
        fullness=_clamp(state.fullness - dt * 0.12),
        energy=_clamp(state.energy + dt * (2.0 if asleep else -0.15)),
        happiness=_clamp(state.happiness - dt * 0.06),
    )
    if state.mode in GRIPPED:
        mode = ("panic" if state.t >= PANIC_AFTER
                else "scared" if state.t >= SCARED_AFTER else "held")
        return replace(state, mode=mode)
    if state.mode == "fall":
        return state
    if asleep:
        return _enter(state, "happy") if state.energy >= 95 and state.t >= SHORTEST_NAP else state
    if state.energy < 8 and state.mode != "sleepy":
        return _enter(state, "sleepy")
    if state.t >= DURATION[state.mode]:
        if state.mode == "sleepy":
            return _enter(state, "sleep")
        return _enter(state, _choose(state, rng, coding))
    return state


def grab(state):
    return _enter(state, "held", grip=0.0)


def release(state, speed):
    if state.mode not in GRIPPED:
        return state
    return _enter(state, "fall", grip=state.t, thrown=speed > HARD_THROW,
                  happiness=state.happiness - (8 if state.t >= SCARED_AFTER else 0))


def landed(state, impact):
    if state.mode != "fall":
        return state
    if state.thrown:
        return _enter(state, "dizzy")
    if state.grip >= PANIC_AFTER:
        return _enter(state, "cry")
    if state.grip >= SCARED_AFTER:
        return _enter(state, "sad")
    return _enter(state, "dizzy" if impact > HARD_LANDING else "joy")


def poke(state):
    if state.mode in BUSY:
        return state
    if state.mode == "sleep":
        return _enter(state, "surprised", pokes=0)
    pokes = state.pokes + 1 if state.since_poke < POKE_WINDOW else 1
    if pokes >= 5:
        mode = "angry"
    elif pokes >= 3:
        mode = "suspicious"
    else:
        mode = "surprised"
    return _enter(state, mode, pokes=pokes, since_poke=0.0)


def stroke(state):
    if state.mode in BUSY:
        return state
    return _enter(state, "love", happiness=state.happiness + 8, pokes=0)


ACTION_EFFECTS = {
    "eat": {"fullness": 30, "happiness": 5},
    "drink": {"energy": 20},
    "dance": {"happiness": 12, "energy": -6},
    "run": {"happiness": 6, "energy": -4},
    "chase": {"happiness": 6, "energy": -4},
}


def act(state, mode):
    """A request from the menu or a toy. Ignored while being held or falling."""
    if state.mode in BUSY:
        return state
    changes = {key: getattr(state, key) + delta
               for key, delta in ACTION_EFFECTS.get(mode, {}).items()}
    return _enter(state, mode, **changes)
