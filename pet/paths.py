"""Where the pet may write files."""
import os
import sys
from pathlib import Path

NAME = "Clawd-Pet"
OLD_NAME = "DesktopPet"


def data_dir(name=NAME):
    """The project folder when run from source, AppData when installed."""
    if getattr(sys, "frozen", False):
        return Path(os.environ.get("APPDATA", Path.home())) / name
    return Path(__file__).resolve().parent.parent
