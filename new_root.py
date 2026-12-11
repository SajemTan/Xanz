#!/usr/bin/python3

import yaml
import datetime
import sys
import random
from collections import defaultdict

cons = list("pbtdszkg'fxwlj") + ['th']

patstr = '''
agent agentive    _á__(e)
ints  intensive   _a_a_
pass  passive     _á_e_
stat  stative     _a_i_
perf  perfective  _e_á_
pat   patient     _e_y_
mid   middle      _eu_eu_
wit   witnessive  _eu_éú_
ins   instrument  _ó_a_
act   active      _u_í_
caus  causative   _y_o_
'''
pats = {l.split()[0]: l.split()[1] for l in patstr.strip().splitlines()}
pats['part'] = 'participle'
pats['svc'] = 'SVC'

if len(sys.argv) == 1:
    with open('lexicon.yaml') as fin:
        blob = yaml.safe_load(fin)
        n = 0
        while n < 10:
            r = ''.join(random.choice(cons) for i in range(3))
            if r in blob:
                continue
            print(r)
            n += 1
elif 'help' in sys.argv[1] or sys.argv[1] == '-h':
    print('./new_root.py -> random root list')
    print('./new_root.py root head role1 def1 def2 role2 def1 def2 -> add entry')
    print(patstr)
    print('role = perf:part, perf:svc: sub entries')
else:
    lines = [sys.argv[1] + ':',
             '  date: ' + datetime.date.today().isoformat(),
             '  head: ' + sys.argv[2]]
    dct = defaultdict(list)
    cur = ()
    for w in sys.argv[3:]:
        if w in pats or all(p in pats for p in w.split(':')):
            cur = tuple(w.split(':'))
            if len(cur) > 1:
                for i in range(len(cur)):
                    dct[cur[:i]] += []
        else:
            dct[cur].append(w)
    for k in sorted(dct.keys()):
        if not k:
            continue
        l = '  '*len(k)
        if len(k) > 1:
            l += '- '
        l += pats[k[-1]] + ':'
        lines.append(l)
        for v in dct[k]:
            lines.append('  '*(len(k)+1) + '- ' + v)
    print('\n'.join(lines))
    with open('lexicon.yaml', 'a') as fout:
        print('\n'.join(lines), file=fout)
