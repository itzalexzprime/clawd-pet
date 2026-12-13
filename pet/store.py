"""Remembers moods and size between runs."""
import json

from .paths import data_dir

PATH = data_dir() / "state.json"
LIMITS = {"fullness": (0, 100, 70), "energy": (0, 100, 80),
          "happiness": (0, 100, 70), "scale": (2, 4, 3),
          "count": (1, 30, 1)}


def load(path=PATH):
    """Returns saved values; anything missing or invalid falls back to default."""
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        saved = {}
    if not isinstance(saved, dict):
        saved = {}
    result = {}
    for key, (low, high, default) in LIMITS.items():
        value = saved.get(key)
        valid = isinstance(value, (int, float)) and low <= value <= high
        result[key] = value if valid else default
    return {**result, "scale": int(result["scale"]), "count": int(result["count"])}


def save(values, path=PATH):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(values), encoding="utf-8")
    except OSError:
        pass  # a read-only folder only costs the pet its memory
