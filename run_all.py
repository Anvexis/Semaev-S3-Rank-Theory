#!/usr/bin/env python3
"""Run preserved experiments and generate a CSV from the two census logs."""
import ast
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ('ser_lab_v10', 'ser_lab_v11', 'scr_lab_v1', 'scr_lab_v11')
FIELDS = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 43)


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled; do not use -O.')
    results = ROOT / 'results'
    results.mkdir(exist_ok=True)
    logs = {}
    for name in SCRIPTS:
        proc = subprocess.run([sys.executable, str(ROOT / 'experiments' / (name + '.py'))],
                              cwd=ROOT, capture_output=True, text=True, check=True)
        logs[name] = proc.stdout
        (results / (name + '.txt')).write_text(proc.stdout, encoding='utf-8')
        print(proc.stdout, end='')
    pattern = r'p=\s*(\d+): nonsingular=(\{[^}]+\}); singular=(\{[^}]+\}); PASS'
    census = {int(p): (ast.literal_eval(n), ast.literal_eval(s))
              for p, n, s in re.findall(pattern, logs['scr_lab_v1'])}
    pattern = (r'p=\s*(\d+): rank2 square=(\d+), nonsquare=(\d+), zero=(\d+);[^\n]*\n'
               r'\s*rank3 zero=(\d+); max defects per curve=(\d+), max rational defects=(\d+); triples=(\d+)')
    chars = {int(row[0]): tuple(map(int, row[1:])) for row in re.findall(pattern, logs['scr_lab_v11'])}
    assert tuple(census) == tuple(chars) == FIELDS
    with (results / 'rank_census.csv').open('w', newline='', encoding='utf-8') as f:
        out = csv.writer(f)
        out.writerow(['p','triples','smooth_rank2','smooth_rank3','singular_rank1','singular_rank2',
                      'singular_rank3','rank2_square','rank2_nonsquare','rank2_zero','rank3_zero',
                      'max_defects_per_curve','max_rational_defects_per_curve'])
        for p in FIELDS:
            n, s = census[p]
            sq, ns, zero, r3zero, maximum, rational, total = chars[p]
            assert n[2] == sq + ns + zero and total == p**3
            out.writerow([p,total,n[2],n[3],s[1],s[2],s[3],sq,ns,zero,r3zero,maximum,rational])
    print('All four experiments passed; rank_census.csv written.')


if __name__ == '__main__':
    main()
