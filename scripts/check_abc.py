import os, datetime

for root, dirs, files in os.walk(r'FINALREPORT\ABC'):
    for f in files:
        fp = os.path.join(root, f)
        mtime = datetime.datetime.fromtimestamp(os.path.getmtime(fp))
        print(f'{fp:40s} | {os.path.getsize(fp):10d} | {mtime}')
