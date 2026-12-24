"""Alphapraxis scoring rules v4 (12 Dec 2026). Run: python3 score.py"""
import sys; sys.path.insert(0, '.')
from systems import SYSTEMS, CRIT

def val(x, run):
    if x == 'NT': return 0 if run == 'low' else 2
    if x == '1?': return 1 if run == 'low' else 2
    return x

def verdict(s, run):
    g = {k: val(s[k], run) for k in CRIT}
    if g['P'] == 0: return 'Function', g
    if g['S'] == 2 and g['P'] == 2 and g['E'] == 2 and g['T1'] == 2 and g['T2'] + g['T3'] + g['T4'] >= 4:
        return 'Zero point', g
    return 'Patterned observer', g

def level(g, sig_raw):
    if g['Sig'] == 2 or g['Rec'] == 2:
        m = g['M']; band = 'low' if m <= 1 else ('middle' if m <= 3 else 'high')
        return f'Level 2 ({band})'
    return 'Level 1'

def run(s):
    lo, glo = verdict(s, 'low'); hi, ghi = verdict(s, 'high')
    firm = lo == hi
    open_ = [k for k in ['S','P','E','T1','T2','T3','T4'] if s[k] in ('NT','1?')]
    lev = ''
    if lo == 'Zero point':
        l1, l2 = level(glo, s['Sig']), level(ghi, s['Sig'])
        lev = l1 if l1 == l2 else f'{l1} (provisional; {l2} if Sig or Rec test passes)'
    elif hi == 'Zero point':
        lev = '(if zero point) ' + level(ghi, s['Sig'])
    return dict(verdict=lo, firm=firm, if_tested=hi, open=open_, level=lev,
                wiring_low=glo['T2']+glo['T3']+glo['T4'], wiring_high=ghi['T2']+ghi['T3']+ghi['T4'])

if __name__ == '__main__':
    for sid, name, grp, stage, sc, gr, author, note in SYSTEMS:
        r = run(sc)
        tag = 'firm' if r['firm'] else f"PROVISIONAL -> {r['if_tested']} if {','.join(r['open'])} pass"
        print(f"{name[:45]:45} {r['verdict']:18} {tag:45} wiring {r['wiring_low']}-{r['wiring_high']}  {r['level']}")
