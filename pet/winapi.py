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


_PROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
_QUERY_LIMITED = 0x1000
_user32.EnumWindows.argtypes = [_PROC, wintypes.LPARAM]
_user32.IsWindowVisible.argtypes = [wintypes.HWND]
_user32.GetClassNameW.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
_user32.GetWindowThreadProcessId.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
_kernel32.OpenProcess.restype = wintypes.HANDLE
_kernel32.OpenProcess.argtypes = [wintypes.DWORD, wintypes.BOOL, wintypes.DWORD]
_kernel32.QueryFullProcessImageNameW.argtypes = [
    wintypes.HANDLE, wintypes.DWORD, wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD)]
_kernel32.CloseHandle.argtypes = [wintypes.HANDLE]


def _program_name(process_id):
    handle = _kernel32.OpenProcess(_QUERY_LIMITED, False, process_id)
    if not handle:
        return ""  # a protected program; its window class can still be read
    try:
        size = wintypes.DWORD(1024)
        path = ctypes.create_unicode_buffer(size.value)
        found = _kernel32.QueryFullProcessImageNameW(handle, 0, path, ctypes.byref(size))
        return path.value.rsplit("\\", 1)[-1] if found else ""
    finally:
        _kernel32.CloseHandle(handle)


def visible_windows():
    """(program name, window class) of every window that is open."""
    found = []

    def visit(window, _):
        if _user32.IsWindowVisible(window):
            window_class = ctypes.create_unicode_buffer(256)
            _user32.GetClassNameW(window, window_class, 256)
            process_id = wintypes.DWORD()
            _user32.GetWindowThreadProcessId(window, ctypes.byref(process_id))
            found.append((_program_name(process_id.value), window_class.value))
        return True

    _user32.EnumWindows(_PROC(visit), 0)
    return found


def claim_single_instance(name="DesktopPetSingleInstance"):
    """Returns a handle to keep alive, or None if a pet is already running."""
    handle = _kernel32.CreateMutexW(None, False, name)
    return None if ctypes.get_last_error() == ALREADY_EXISTS else handle
