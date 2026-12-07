import os

for root, dirs, files in os.walk("."):
    # skip hidden/venv dirs for readability
    dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
    for f in files:
        path = os.path.join(root, f)
        try:
            size = os.path.getsize(path)
        except OSError:
            size = -1
        print(f"{path} ({size} bytes)")
