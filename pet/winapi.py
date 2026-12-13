"""The few Windows calls the pet needs."""
import ctypes
from ctypes import wintypes

MONITOR_NEAREST = 2
ALREADY_EXISTS = 183


class _MonitorInfo(ctypes.Structure):
    _fields_ = [("size", wintypes.DWORD), ("monitor", wintypes.RECT),
                ("work", wintypes.RECT), ("flags", wintypes.DWORD)]


_user32 = ctypes.WinDLL("user32", use_last_error=True)
_kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
_user32.MonitorFromPoint.argtypes = [wintypes.POINT, wintypes.DWORD]
_user32.MonitorFromPoint.restype = wintypes.HANDLE
_user32.GetMonitorInfoW.argtypes = [wintypes.HANDLE, ctypes.POINTER(_MonitorInfo)]
_kernel32.CreateMutexW.restype = wintypes.HANDLE


def make_dpi_aware():
    """Must run before the first window, or positions are off on scaled screens."""
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except (AttributeError, OSError):
        _user32.SetProcessDPIAware()


def work_area(x, y):
    """(left, top, right, bottom) of the screen at (x, y), without the taskbar."""
    monitor = _user32.MonitorFromPoint(wintypes.POINT(int(x), int(y)), MONITOR_NEAREST)
    info = _MonitorInfo(size=ctypes.sizeof(_MonitorInfo))
    if not _user32.GetMonitorInfoW(monitor, ctypes.byref(info)):
        raise ctypes.WinError(ctypes.get_last_error())
    return info.work.left, info.work.top, info.work.right, info.work.bottom


def claim_single_instance(name="DesktopPetSingleInstance"):
    """Returns a handle to keep alive, or None if a pet is already running."""
    handle = _kernel32.CreateMutexW(None, False, name)
    return None if ctypes.get_last_error() == ALREADY_EXISTS else handle
