import psutil
for p in sorted(psutil.process_iter(['pid', 'name']), key=lambda x: x.info['name'].lower()):
    try:
        print(f"{p.info['pid']:6d} {p.info['name']}")
    except:
        pass
