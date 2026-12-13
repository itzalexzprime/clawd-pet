"""Remembers moods and size between runs."""
import json

from .paths import OLD_NAME, data_dir

PATH = data_dir() / "state.json"
OLD_PATH = data_dir(OLD_NAME) / "state.json"
LIMITS = {"fullness": (0, 100, 70), "energy": (0, 100, 80),
          "happiness": (0, 100, 70), "scale": (2, 4, 3),
          "count": (1, 30, 1)}


def load(path=PATH, old_path=None):
    """Returns saved values; anything missing or invalid falls back to default."""
    if old_path and not path.exists() and old_path.exists():
        path = old_path          # saved before the app was renamed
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
