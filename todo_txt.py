#!/usr/bin/env python3
"""Todo.txt CLI — add, list, done, filter, prioritize."""
import sys, os, re
from datetime import date
FILE = os.path.expanduser("~/.todo.txt")
def load(): return open(FILE).read().splitlines() if os.path.exists(FILE) else []
def save(items):
    with open(FILE, "w") as f: f.write("\n".join(items) + "\n")
def cli():
    if len(sys.argv) < 2: print("Usage: todo_txt add|list|done|pri TEXT"); sys.exit(1)
    cmd = sys.argv[1]; items = load()
    if cmd == "add":
        text = " ".join(sys.argv[2:]); items.append(f"{date.today()} {text}")
        save(items); print(f"  Added #{len(items)}: {text}")
    elif cmd == "list":
        filt = sys.argv[2].lower() if len(sys.argv) > 2 else ""
        for i, item in enumerate(items, 1):
            if item.startswith("x "): continue
            if filt and filt not in item.lower(): continue
            print(f"  {i:>3}. {item}")
    elif cmd == "done":
        idx = int(sys.argv[2]) - 1
        if 0 <= idx < len(items): items[idx] = f"x {date.today()} {items[idx]}"; save(items); print(f"  Done: {items[idx]}")
    elif cmd == "pri":
        idx = int(sys.argv[2]) - 1; pri = sys.argv[3].upper()
        if 0 <= idx < len(items): items[idx] = f"({pri}) {items[idx]}"; save(items); print(f"  Prioritized: {items[idx]}")
    elif cmd == "count": active = sum(1 for i in items if not i.startswith("x ")); print(f"  {active} active / {len(items)} total")
if __name__ == "__main__": cli()
