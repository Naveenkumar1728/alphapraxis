import sys; sys.path.insert(0,'.')
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from machines import MACHINES, DECIDE_M
from sheetlib import add_matrix
from score import run, verdict

def gate(row):
    r = run(row[4]); lo, g = verdict(row[4],'low')
    if lo == 'Function': return "P = 0 (nothing learned and kept by the system itself)"
    fails = [k for k in ['S','P','E','T1'] if g[k] != 2]
    if g['T2']+g['T3']+g['T4'] < 4: fails.append('wiring < 4')
    return "Stopped by: " + ", ".join(fails) if lo != 'Zero point' else "Passes all gates"
def noE(row):
    sc = dict(row[4]); sc['E'] = 2
    return run(sc)['verdict']

def readme(ws, title, lines):
    for i,(t,b) in enumerate([(title,True)]+lines,1):
        c = ws.cell(i,1,t); c.font = Font(bold=b, size=13 if i==1 else 11); c.alignment = Alignment(wrap_text=True)
    ws.column_dimensions["A"].width = 140

MACH_README = [
("Rules: frozen rules v4 (copy and SHA-256 hashes in scoring/rules-v4-frozen/). No rule was changed for this list.", False),
("Scoring convention for machines: a part missing from a PUBLISHED design = 0; design or behaviour not published = NT (run low and high). Maker claims only = grade C.", False),
("Saying 'I feel' scores nothing. Only what the system stores, re-adapts and how its states spread counts.", False),
("DayDreamer is a calibration row, not a test: it prompted gate E (#72).", False),
("'If E were not required' column: the verdict with E forced to 2, to show how much gate E alone is doing.", False),
("Scored by Claude (an AI system), which knows the theory, so this is not blind.", False),
]
EXTRA_M = [("Decided by", gate, 30), ("If E were not required", noE, 16), ("What the system is", lambda r: r[7], 50),
           ("Deciding tests", lambda r: DECIDE_M.get(r[0], ""), 40), ("Source", lambda r: r[8], 30)]

if __name__ == "__main__":
    wb = Workbook(); readme(wb.active, "Alphapraxis machine list, rules v4 (23 Dec 2026)", MACH_README); wb.active.title = "Read me"
    add_matrix(wb, "Machines", MACHINES, EXTRA_M)
    wb.save("../data/alphapraxis-machine-list-v4.xlsx"); print("saved")
