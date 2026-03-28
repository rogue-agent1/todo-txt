#!/usr/bin/env python3
"""todo.txt format task manager."""
import sys, os, re
from datetime import date

FILE = os.environ.get('TODO_FILE', 'todo.txt')

def load():
    if not os.path.exists(FILE): return []
    return [l.rstrip('\n') for l in open(FILE) if l.strip()]

def save(tasks): open(FILE, 'w').write('\n'.join(tasks) + '\n')

def add(text):
    tasks = load()
    tasks.append(f"{date.today()} {text}")
    save(tasks)
    print(f"Added #{len(tasks)}: {text}")

def ls(filter_str=None):
    tasks = load()
    for i, t in enumerate(tasks, 1):
        if filter_str and filter_str.lower() not in t.lower(): continue
        status = '✓' if t.startswith('x ') else ' '
        print(f"  [{status}] {i:3d}. {t}")
    print(f"\n{len(tasks)} total tasks")

def done(n):
    tasks = load()
    if not tasks[n-1].startswith('x '):
        tasks[n-1] = f"x {date.today()} {tasks[n-1]}"
    save(tasks)
    print(f"Completed #{n}")

def pri(n, p):
    tasks = load()
    tasks[n-1] = re.sub(r'^\([A-Z]\) ', '', tasks[n-1])
    tasks[n-1] = f"({p.upper()}) {tasks[n-1]}"
    save(tasks)
    print(f"Set #{n} priority ({p.upper()})")

if __name__ == '__main__':
    if len(sys.argv) < 2: ls(); sys.exit(0)
    cmd = sys.argv[1]
    if cmd == 'add': add(' '.join(sys.argv[2:]))
    elif cmd == 'ls': ls(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == 'done': done(int(sys.argv[2]))
    elif cmd == 'pri': pri(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'rm':
        tasks = load(); tasks.pop(int(sys.argv[2])-1); save(tasks); print("Removed.")
    else: print(f"Unknown: {cmd}. Commands: add, ls, done, pri, rm")
