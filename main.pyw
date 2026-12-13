"""Double-click this file to start the pet. Right-click the pet to quit."""
import traceback
from pathlib import Path

from pet import winapi
from pet.paths import data_dir

LOG = data_dir() / "error.log"


def main():
    winapi.make_dpi_aware()
    handle = winapi.claim_single_instance()
    if handle is None:
        return
    try:
        from pet.pack import Pack
        Pack().run()
    except Exception:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        LOG.write_text(traceback.format_exc(), encoding="utf-8")
        from tkinter import messagebox
        messagebox.showerror("Desktop Pet", f"The pet crashed. Details are in {LOG.name}.")
        raise


if __name__ == "__main__":
    main()
