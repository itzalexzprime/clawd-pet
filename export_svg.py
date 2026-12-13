"""Saves every emotion as an animated SVG, plus a gallery page."""
from pathlib import Path

from pet import art, emotions, svg

OUTPUT = Path(__file__).resolve().parent / "svg"


def main():
    loaded = art.load()
    OUTPUT.mkdir(exist_ok=True)
    cards = []
    for name in emotions.NAMES:
        frames = [emotions.frame(loaded, name, t) for t in range(emotions.TICKS)]
        (OUTPUT / f"{name}.svg").write_text(svg.animated(frames), encoding="utf-8")
        cards.append(f'<figure><img src="{name}.svg" alt="{name}"><figcaption>{name}</figcaption></figure>')
    page = ("<!doctype html><meta charset=utf-8><title>Pet emotions</title><style>"
            "body{font:15px system-ui;background:#faf7f2;display:grid;gap:12px;"
            "grid-template-columns:repeat(auto-fill,minmax(200px,1fr));padding:20px}"
            "figure{margin:0;background:#fff;border-radius:10px;padding:12px;text-align:center}"
            "img{width:100%}</style>" + "".join(cards))
    (OUTPUT / "gallery.html").write_text(page, encoding="utf-8")
    print(f"Saved {len(cards)} SVG files to {OUTPUT.name}/")


if __name__ == "__main__":
    main()
