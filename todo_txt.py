#!/usr/bin/env python3
"""todo_txt - Manage tasks in todo.txt format."""
import sys, re, os
from datetime import date

FILE = os.environ.get('TODO_FILE', 'todo.txt')

def load():
    if not os.path.exists(FILE): return []
    return [l.rstrip('\n') for l in open(FILE) if l.strip()]

def save(tasks):
    with open(FILE, 'w') as f:
        for t in tasks: f.write(t + '\n')

def add(text, priority=None):
    tasks = load()
    today = date.today().isoformat()
    line = f"({priority}) " if priority else ''
    line += f"{today} {text}"
    tasks.append(line)
    save(tasks)
    print(f"  Added #{len(tasks)}: {line}")

def ls(context=None, project=None, priority=None):
    tasks = load()
    for i, t in enumerate(tasks, 1):
        if t.startswith('x '): continue
        if context and f'@{context}' not in t: continue
        if project and f'+{project}' not in t: continue
        if priority and not t.startswith(f'({priority})'): continue
        print(f"  {i:3}. {t}")

def done(num):
    tasks = load()
    if 1 <= num <= len(tasks):
        if not tasks[num-1].startswith('x '):
            tasks[num-1] = f"x {date.today().isoformat()} {tasks[num-1]}"
        save(tasks)
        print(f"  ✅ Done: {tasks[num-1]}")

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage:\n  todo_txt.py add TEXT [-p A]\n  todo_txt.py list [@ctx] [+proj]\n  todo_txt.py done N"); return
    if args[0] == 'add':
        p = args[args.index('-p')+1] if '-p' in args else None
        text = ' '.join(a for a in args[1:] if a not in ('-p', p))
        add(text, p)
    elif args[0] in ('list','ls'):
        ctx = next((a[1:] for a in args[1:] if a.startswith('@')), None)
        proj = next((a[1:] for a in args[1:] if a.startswith('+')), None)
        ls(ctx, proj)
    elif args[0] == 'done': done(int(args[1]))

if __name__ == '__main__': main()
