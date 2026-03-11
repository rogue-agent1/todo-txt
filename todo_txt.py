#!/usr/bin/env python3
"""todo_txt - Manage todo.txt format files. Zero deps."""
import sys, os, datetime
FILE = os.environ.get("TODO_FILE", "todo.txt")
def load(): return open(FILE).readlines() if os.path.exists(FILE) else []
def save(lines): open(FILE, "w").writelines(lines)
def main():
    if len(sys.argv) < 2:
        print("Usage: todo_txt.py <add|list|done|rm|pri> [args]"); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "add":
        text = " ".join(sys.argv[2:])
        date = datetime.date.today().isoformat()
        with open(FILE, "a") as f: f.write(f"{date} {text}\n")
        print(f"Added: {text}")
    elif cmd == "list":
        for i, line in enumerate(load(), 1):
            done = "✓" if line.startswith("x ") else " "
            print(f"{i:3d} [{done}] {line.rstrip()}")
    elif cmd == "done":
        idx = int(sys.argv[2]) - 1
        lines = load()
        if not lines[idx].startswith("x "):
            lines[idx] = f"x {datetime.date.today().isoformat()} {lines[idx]}"
        save(lines); print(f"Done: {lines[idx].rstrip()}")
    elif cmd == "rm":
        idx = int(sys.argv[2]) - 1
        lines = load(); removed = lines.pop(idx)
        save(lines); print(f"Removed: {removed.rstrip()}")
    elif cmd == "pri":
        idx = int(sys.argv[2]) - 1; pri = sys.argv[3].upper()
        lines = load(); lines[idx] = f"({pri}) {lines[idx]}"
        save(lines); print(f"Priority set: {lines[idx].rstrip()}")
if __name__ == "__main__": main()
