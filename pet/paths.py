"""Where the pet may write files."""
import os
import sys
from pathlib import Path


def data_dir():
    """The project folder when run from source, AppData when installed."""
    if getattr(sys, "frozen", False):
        return Path(os.environ.get("APPDATA", Path.home())) / "DesktopPet"
    return Path(__file__).resolve().parent.parent
