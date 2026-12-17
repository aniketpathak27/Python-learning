from pathlib import Path
# 11. Write a python program to rename a file to "renamed_by_python.txt"

old = Path(__file__).parent / "old.txt"
new = Path(__file__).parent / "renamed_by_python.txt"

if not old.exists():
    print(f"File not found: {old}")
else:
    old.replace(new)
    print(f"Renamed to: {new.name}")
