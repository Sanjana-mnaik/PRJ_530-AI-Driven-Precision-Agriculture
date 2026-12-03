import ctypes

user32 = ctypes.windll.user32
titles = []

def enum_windows_callback(hwnd, extra):
    if user32.IsWindowVisible(hwnd):
        length = user32.GetWindowTextLengthW(hwnd)
        if length > 0:
            buff = ctypes.create_unicode_buffer(length + 1)
            user32.GetWindowTextW(hwnd, buff, length + 1)
            titles.append(buff.value)
    return True

EnumWindowsProc = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
user32.EnumWindows(EnumWindowsProc(enum_windows_callback), 0)

for t in titles:
    if any(k in t.lower() for k in ['wps', 'part-c', 'krishiai', 'word', 'doc']):
        print(f"Window: {t}")
