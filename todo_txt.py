#!/usr/bin/env python3
"""todo_txt — Manage todo.txt format task lists."""
import sys, os, re, argparse
from datetime import datetime
from pathlib import Path

DEFAULT = Path.home() / 'todo.txt'

def load(path): return [l.rstrip('\n') for l in open(path)] if path.exists() else []
def save(path, lines): path.write_text('\n'.join(lines) + '\n' if lines else '')

def parse_task(line):
    done = line.startswith('x ')
    pri_m = re.match(r'^\(([A-Z])\) ', line[2:] if done else line)
    pri = pri_m.group(1) if pri_m else None
    projects = re.findall(r'\+(\S+)', line)
    contexts = re.findall(r'@(\S+)', line)
    return {'raw': line, 'done': done, 'priority': pri, 'projects': projects, 'contexts': contexts}

def cmd_list(a):
    lines = load(Path(a.file))
    tasks = [parse_task(l) for l in lines if l.strip()]
    if a.project: tasks = [t for t in tasks if a.project in t['projects']]
    if a.context: tasks = [t for t in tasks if a.context in t['contexts']]
    if not a.all: tasks = [t for t in tasks if not t['done']]
    tasks.sort(key=lambda t: (t['done'], t['priority'] or 'Z'))
    for i, t in enumerate(tasks, 1):
        icon = '✅' if t['done'] else ('🔴' if t['priority']=='A' else '🟡' if t['priority']=='B' else '⬜')
        print(f'{i:>3}. {icon} {t["raw"]}')
    print(f'\n{sum(1 for t in tasks if not t["done"])} pending, {sum(1 for t in tasks if t["done"])} done')

def cmd_add(a):
    lines = load(Path(a.file))
    task = ' '.join(a.text)
    if a.priority: task = f'({a.priority.upper()}) {task}'
    task = f'{datetime.now():%Y-%m-%d} {task}'
    lines.append(task)
    save(Path(a.file), lines)
    print(f'Added: {task}')

def cmd_done(a):
    lines = load(Path(a.file))
    idx = a.num - 1
    active = [i for i, l in enumerate(lines) if l.strip() and not l.startswith('x ')]
    if 0 <= idx < len(active):
        i = active[idx]
        lines[i] = f'x {datetime.now():%Y-%m-%d} {lines[i]}'
        save(Path(a.file), lines)
        print(f'Done: {lines[i]}')
    else: print('Invalid task number')

def cmd_projects(a):
    lines = load(Path(a.file))
    projects = set()
    for l in lines:
        projects.update(re.findall(r'\+(\S+)', l))
    for p in sorted(projects): print(f'  +{p}')

def main():
    p = argparse.ArgumentParser(description='todo.txt manager')
    p.add_argument('--file','-f', default=str(DEFAULT))
    s = p.add_subparsers(dest='cmd', required=True)
    sl = s.add_parser('list'); sl.add_argument('--all',action='store_true')
    sl.add_argument('--project','-p'); sl.add_argument('--context','-c')
    sl.set_defaults(func=cmd_list)
    sa = s.add_parser('add'); sa.add_argument('text',nargs='+'); sa.add_argument('--priority','-p')
    sa.set_defaults(func=cmd_add)
    sd = s.add_parser('done'); sd.add_argument('num',type=int); sd.set_defaults(func=cmd_done)
    s.add_parser('projects').set_defaults(func=cmd_projects)
    a = p.parse_args(); a.func(a)

if __name__=='__main__': main()
