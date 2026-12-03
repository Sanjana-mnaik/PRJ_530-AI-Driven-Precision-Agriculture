import psutil

for p in psutil.process_iter(['pid', 'name', 'cmdline']):
    try:
        # Check python or word processes
        name = p.info['name'].lower()
        if 'word' in name or 'python' in name:
            cmd = ' '.join(p.info['cmdline'] or [])
            print(f"PID {p.info['pid']} ({p.info['name']}): {cmd[:100]}")
    except:
        pass
