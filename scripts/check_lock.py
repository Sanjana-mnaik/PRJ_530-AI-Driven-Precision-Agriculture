import ctypes
from ctypes import wintypes

rstrtmgr = ctypes.WinDLL("rstrtmgr.dll")

CCH_RM_SESSION_KEY = 32
CCH_RM_MAX_APP_NAME = 255
CCH_RM_MAX_SVC_NAME = 63

class FILETIME(ctypes.Structure):
    _fields_ = [("dwLowDateTime", wintypes.DWORD), ("dwHighDateTime", wintypes.DWORD)]

class RM_UNIQUE_PROCESS(ctypes.Structure):
    _fields_ = [("dwProcessId", wintypes.DWORD), ("ProcessStartTime", FILETIME)]

class RM_PROCESS_INFO(ctypes.Structure):
    _fields_ = [
        ("Process", RM_UNIQUE_PROCESS),
        ("strAppName", wintypes.WCHAR * (CCH_RM_MAX_APP_NAME + 1)),
        ("strServiceShortName", wintypes.WCHAR * (CCH_RM_MAX_SVC_NAME + 1)),
        ("ApplicationType", ctypes.c_int),
        ("AppStatus", wintypes.UINT),
        ("TSSessionId", wintypes.DWORD),
        ("bRestartable", wintypes.BOOL),
    ]

def check_file(path):
    session_handle = wintypes.DWORD()
    session_key = ctypes.create_unicode_buffer(CCH_RM_SESSION_KEY + 1)
    
    res = rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key)
    if res != 0:
        print(f"RmStartSession error: {res}")
        return

    try:
        files = (wintypes.LPCWSTR * 1)(path)
        res = rstrtmgr.RmRegisterResources(session_handle, 1, files, 0, None, 0, None)
        if res != 0:
            print(f"RmRegisterResources error: {res}")
            return

        needed = wintypes.UINT(0)
        count = wintypes.UINT(0)
        reasons = wintypes.DWORD(0)

        res = rstrtmgr.RmGetList(session_handle, ctypes.byref(needed), ctypes.byref(count), None, ctypes.byref(reasons))
        if res == 234: # ERROR_MORE_DATA
            count.value = needed.value
            apps = (RM_PROCESS_INFO * needed.value)()
            res = rstrtmgr.RmGetList(session_handle, ctypes.byref(needed), ctypes.byref(count), apps, ctypes.byref(reasons))
            if res == 0:
                print(f"Found {count.value} locking processes:")
                for i in range(count.value):
                    print(f"  PID {apps[i].Process.dwProcessId}: {apps[i].strAppName}")
                return
            else:
                print(f"RmGetList (second call) error: {res}")
        elif res == 0:
            print("No processes locking the file according to RestartManager.")
        else:
            print(f"RmGetList error: {res}")
    finally:
        rstrtmgr.RmEndSession(session_handle)

if __name__ == "__main__":
    check_file(r"C:\PRJ-530\FINALREPORT\PART-C_KRISHIAI_FINAL.docx")
