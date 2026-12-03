import os

exclude_dirs = {'.venv', '.venv_repaired', '.git', 'node_modules', '__pycache__', 'dataset'}

found = []
for root, dirs, files in os.walk(r'c:\PRJ-530'):
    dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith('.')]
    for f in files:
        f_lower = f.lower()
        if any(ext in f_lower for ext in ['.png', '.jpg', '.jpeg', '.pdf', '.docx', '.txt']) and any(kw in f_lower for kw in ['accept', 'email', 'conference', 'plagiar', 'similar', 'ncdte', 'enclos', 'cert', 'c1', 'c2', 'c3', 'c4', 'appendix']):
            found.append(os.path.join(root, f))

with open(r'c:\PRJ-530\scripts\found_enclosure_files.txt', 'w', encoding='utf-8') as out:
    for item in found:
        out.write(item + '\n')

print(f"Found {len(found)} candidate files.")
