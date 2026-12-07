import os

files = [
    "calculator/pkg/calculator.py",
    "calculator/main.py",
    "calculator/tests.py",
    "calculator/pkg/render.py",
    "calculator/README.md",
    "main.py",
]

for f in files:
    if not os.path.isfile(f):
        print(f"=== {f} : MISSING ===")
        continue
    print(f"\n{'='*60}\n=== {f} ===\n{'='*60}")
    with open(f) as fh:
        print(fh.read())