"""What the pet says, and the bubble it says it in."""
from tkinter import font as tkfont

FONT = ("Segoe UI", 11, "bold")

LINES = {
    "happy": ("hehe", "good day!"), "joy": ("wheee!", "safe!"),
    "love": ("love you", "more pets!"), "excited": ("yay!!",), "wave": ("hi!",),
    "curious": ("what's that?",), "thinking": ("hmm...",), "bored": ("so bored...",),
    "suspicious": ("hey...", "watch it"), "sad": ("that was high...",),
    "cry": ("don't do that!", "*sniff*"), "angry": ("stop poking!",),
    "rage": ("GRRR!",), "surprised": ("!",), "held": ("hey!", "where to?"),
    "scared": ("put me down!", "too high!"), "panic": ("HELP!!", "AAAAA!"),
    "dizzy": ("so dizzy...",), "sick": ("achoo!",), "hungry": ("feed me?", "snack?"),
    "eat": ("yum!", "nom nom"), "code": ("compiling...", "it works on my desk", "one more bug"),
    "sleepy": ("*yawn*",), "idea": ("I know!",), "cold": ("brrr",), "hot": ("phew",),
    "party": ("party!",), "game": ("one more level",), "read": ("good part...",),
    "drink": ("ahh, coffee",), "search": ("searching...",), "sing": ("la la la",),
    "determined": ("let's do this",), "mischief": ("hehehe",),
}


REPORT = "food {:.0f}\nenergy {:.0f}\njoy {:.0f}"
PAD_X, PAD_Y, TAIL, EDGE = 8, 3, 7, 3


def measure(root):
    """(width, height) of the biggest bubble, in real pixels on this screen."""
    font = tkfont.Font(root=root, font=FONT)
    texts = [REPORT.format(100, 100, 100)] + [t for lines in LINES.values() for t in lines]
    rows = [text.split("\n") for text in texts]
    width = max(font.measure(row) for block in rows for row in block)
    height = max(len(block) for block in rows) * font.metrics("linespace")
    return width + 2 * (PAD_X + EDGE), height + 2 * (PAD_Y + EDGE) + TAIL


def keep_on_screen(centre, bubble_width, window_x, left, right):
    """Slides the bubble's centre so no part of it leaves the screen."""
    half = bubble_width / 2
    return min(max(centre, left - window_x + half), right - window_x - half)


def draw_bubble(canvas, tail_x, bottom, text, screen_left, screen_right):
    """Draws above `bottom`; the screen limits are in canvas coordinates."""
    label = canvas.create_text(tail_x, bottom - TAIL - PAD_Y, text=text, font=FONT, anchor="s",
                               justify="center", fill="#1a1a1a", tags="bubble")
    left, _, right, _ = canvas.bbox(label)
    width = right - left + 2 * (PAD_X + EDGE)
    centre = keep_on_screen(tail_x, width, 0, screen_left, screen_right)
    canvas.move(label, centre - tail_x, 0)
    left, top, right, low = canvas.bbox(label)
    box = canvas.create_rectangle(left - PAD_X, top - PAD_Y, right + PAD_X, low + PAD_Y,
                                  fill="#ffffff", outline="#1a1a1a", width=2, tags="bubble")
    canvas.tag_lower(box, label)
    canvas.create_polygon(tail_x - 5, low + PAD_Y, tail_x + 5, low + PAD_Y, tail_x, bottom,
                          fill="#1a1a1a", tags="bubble")
