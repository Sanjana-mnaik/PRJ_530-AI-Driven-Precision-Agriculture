import ctypes
from ctypes import wintypes
import sys

def get_locking_processes(file_path):
    rstrtmgr = ctypes.WinDLL('rstrtmgr')
    
    session_handle = wintypes.DWORD()
    session_key = (wintypes.WCHAR * 256)()
    
    res = rstrtmgr.RmStartSession(ctypes.byref(session_handle), 0, session_key)
    if res != 0:
        print("RmStartSession failed:", res)
        return []
    
    try:
        files = (ctypes.c_wchar_p * 1)(file_path)
        res = rstrtmgr.RmRegisterResources(session_handle, 1, files, 0, None, 0, None)
        if res != 0:
            print("RmRegisterResources failed:", res)
            return []
        
        proc_info_needed = wintypes.DWORD()
        proc_info = (ctypes.c_byte * 1024)()
        reboot_reasons = wintypes.DWORD()
        
        # RM_PROCESS_INFO structure is 168 bytes
        # We can call RmGetList
        n_procs = wintypes.DWORD(10)
        class RM_UNIQUE_PROCESS(ctypes.Structure):
            _fields_ = [('dwProcessId', wintypes.DWORD), ('ProcessStartTime', wintypes.FILETIME)]
        class RM_PROCESS_INFO(ctypes.Structure):
            _fields_ = [
                ('Process', RM_UNIQUE_PROCESS),
                ('strAppName', wintypes.WCHAR * 256),
                ('strServiceShortName', wintypes.WCHAR * 64),
                ('ApplicationType', ctypes.c_int),
                ('AppStatus', wintypes.ULONG),
                ('TSSessionId', wintypes.DWORD),
                ('bRestartable', wintypes.BOOL)
            ]
        
        procs = (RM_PROCESS_INFO * 10)()
        res = rstrtmgr.RmGetList(session_handle, ctypes.byref(proc_info_needed), ctypes.byref(n_procs), procs, ctypes.byref(reboot_reasons))
        if res != 0 and res != 234: # ERROR_MORE_DATA
            print("RmGetList failed:", res)
            return []
        
        pids = []
        for i in range(n_procs.value):
            pids.append((procs[i].Process.dwProcessId, procs[i].strAppName))
        return pids
    finally:
        rstrtmgr.RmEndSession(session_handle)

import os
target = os.path.abspath('FINALREPORT/PART-C_KRISHIAI_FINAL.docx')
print("Checking target:", target)
procs = get_locking_processes(target)
print("Locking processes:", procs)
for pid, name in procs:
    import psutil
    try:
        p = psutil.Process(pid)
        print(f"Terminating PID {pid} ({name})...")
        p.kill()
        print("Killed!")
    except Exception as e:
        print(f"Could not kill {pid}: {e}")
