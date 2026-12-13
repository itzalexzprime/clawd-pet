"""What the pet says, and the bubble it says it in."""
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


def draw_bubble(canvas, centre_x, bottom, text):
    label = canvas.create_text(centre_x, bottom - 12, text=text, font=FONT,
                               fill="#1a1a1a", tags="bubble")
    left, top, right, low = canvas.bbox(label)
    box = canvas.create_rectangle(left - 8, top - 3, right + 8, low + 3, fill="#ffffff",
                                  outline="#1a1a1a", width=2, tags="bubble")
    canvas.tag_lower(box, label)
    canvas.create_polygon(centre_x - 5, low + 3, centre_x + 5, low + 3, centre_x, low + 10,
                          fill="#1a1a1a", tags="bubble")
