import sys; sys.path.insert(0,'.')
from systems import SYSTEMS, CRIT
from evidence import EVIDENCE, STATES
from score import run
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import FormulaRule

DECIDE = {
"newborn":"Re-check: beam-moving condition (T1) and the sucking-rule reversal (T3), both grade C.",
"fetus":"Associative learning before birth (P); threshold marker not yet testable in the womb.",
"vampbat":"T1: does a vampire bat re-adapt its calls when its echoes or call feedback are altered (frequency-shifted or jammed playback), or modify its own calls toward a partner's in playback (Vrtilek 2025 asks for this)? Also T4 grade C, T2 untested.",
"dragon":"Reversal learning (T3), cross-modal recognition (T2), delayed or episodic-like memory (T4) in bearded dragons.",
"tortoise":"Copying a body action, not a route (T1); reversal learning (T3).",
"frog":"Any social learning of an action, or a learned body map used for two goals (T1).",
"archer":"Reversal or devaluation tests (T3); acting on stored information without a cue (T4).",
"grouper":"Social learning of an action (T1); cross-channel cues (T2); delayed memory (T4); is the headstand learned (Sig)?",
"cuttle":"Copying an action, or a mirror mark test (T1).",
"hermit":"Whole-system state (E) beyond the local shock response; social learning of an action (T1); cross-channel recognition (T2); delayed memory (T4).",
"crayfish":"Social learning of an action (T1); cross-channel recognition (T2); delayed memory (T4).",
"fly":"Does the fly re-adapt when the torque-to-panorama coupling is reversed, or copy an action (T1)?",
"portia":"Any whole-system emotional state (E), e.g. a judgement-bias or anxiety test; cross-modal recognition (T2); re-check signal switching (T1, grade C).",
"worm":"Second-goal use of a learned self-loop (T1); acting on stored information without a cue (T4).",
"jelly":"Does the learned contrast map re-adapt when the contrast-collision link changes (T1)? Flexible choice (T3); delayed memory (T4).",
"bsub":"Does repeated light exposure strengthen the imprint (P)?",
"zebrafish":"Cross-modal recognition (T2); delayed or episodic-like memory (T4).",
"shark":"Copying an action vs local enhancement (T1); any whole-body emotional state (E); reversal and delay tests.",
"mouse":"Level only: help aimed at past helpers (Rec), or a learned receiver-aimed signal (Sig).",
"elephant":"Level only: learned, receiver-aimed, flexible signal (Sig) or reciprocity (Rec).",
"greattit":"Whole-body emotional state (E), e.g. judgement bias; cross-modal (T2); delayed memory (T4).",
"pigeon":"Whole-body emotional state (E); action copying or a re-adapting self-loop (T1).",
"chicken":"Action copying in chickens, or a re-adapting self-loop (T1); quail two-action imitation exists in a related bird.",
"anole":"Emotion (E), self-loop (T1), cross-modal (T2), delayed memory (T4).",
"ant":"Emotion state (E); a learned self-loop that re-adapts when changed, e.g. route relearning after view manipulation (T1).",
"planarian":"Flexible choice (T3) and self-loop (T1) tests; firm even if they pass, because T4 = 0.",
"sponge":"Any lasting change from experience (P).",
"tardi":"Any learning study at all (S, P).",
"hydran":"Associative learning tests (P); any copying (T1); choice and delay tests (T3, T4).",
"honeybee":"Level only: do bees dance more when followers are present, or change the dance when ignored (Sig)?",
}
AGREE = {"human":"Agrees","infant12":"Agrees","newborn":"Agrees (after #65)","fetus":"DIFFERS (Level 1 start)","dog":"Agrees","rat":"Agrees (after #69)","parrot":"Agrees (advance prediction confirmed, #78)","wrasse":"Agrees (advance prediction confirmed, #80)","octopus":"Agrees (advance prediction confirmed, #81)","bumble":"Agrees (advance prediction confirmed, #82)","hydran":"Verdict agrees (provisional, if-pass zero point); level: author L1, rules if-pass L2 low only because Rec untested (#99)",
"vampbat":"DIFFERS since v4b: provisional on T1 (author: zero point, L2 35-45)","corvid":"Agrees","dragon":"DIFFERS (provisional)","ecoli":"Confirm (6 Dec vs 11 Dec)",
"spinal":"Agrees","knee":"Agrees","heart":"Agrees","thermo":"Agrees","lockedin":"Agrees","hm":"Agrees","keller":"Agrees","llm":"Agrees with draft prediction"}

wb = Workbook()
H = Font(bold=True); wrap = Alignment(wrap_text=True, vertical="top")
hdrfill = PatternFill("solid", fgColor="E8EEF7")

# Read me
ws = wb.active; ws.title = "Read me"
lines = [
("Alphapraxis scoring matrix, rules v4, v4d (23 Dec 2026): v4c + one more evidence search on every undecided row", True),
("v4d (23 Dec): rules unchanged. One more search on every undecided row; moved: fruit fly (T1, inverted flight-simulator coupling) and zebrafish (T4, episodic-like) to firm zero points, cat (T1, do-as-I-do) to a firm zero point as a POST-TEST update only (hold-out stays 15 hits, 0 misses, 9 provisional as tested); pigeon T1 and cuttlefish E filled but still provisional. Undecided list: scoring/undecided-list.md.", True),
("v4c (23 Dec): rules unchanged (frozen copy + SHA-256 in scoring/rules-v4-frozen/). Machines tab = 20 real AIs and robots. Hold-out tab = 24 systems whose accepted status was written and hashed (scoring/holdout/holdout-reference.md) before scoring. Scorer knows the theory, so not blind.", True),
("Theory and terms: Naveen kumar Palani. Rules: scoring/rules-v4-frozen/RULES-v4.txt", False),
("", False),
("How it works", True),
("1. Each system gets 0, 1 or 2 on S, P, T1, T2, T3, T4 and Sig, plus a count M (0-4). NT = not tested. 1? = shown at 1, the level-2 test not done.", False),
("2. The Matrix tab runs the fixed rules with formulas. Change a score and the verdict updates.", False),
("3. Each system is run twice: NT and 1? as low (0 and 1), then as high (2). Same verdict = Firm. Different = Provisional, and 'Deciding tests' names what would settle it.", False),
("", False),
("v4b (21 Dec): same rules v4, 66 systems (20 new rows scored as advance predictions before discussion); red team 5 re-scores of T1 for newborn, rat, octopus, wrasse (upgraded to grade B) and vampire bat (now 1?, provisional). Rules v4 (v1-v3 kept in their files). v4 change: a zero point also needs E = 2, a whole-system emotional state (author 12 Dec #72). v3 v3 change: Level 2 entry by Sig = 2 OR Rec = 2 (help aimed at past helpers), author 12 Dec #69; marker (a) may not reuse the reciprocity evidence. v2 Change from v1: T1 = 2 also for a self-loop used for one purpose that re-adapts when the loop is changed (author, 12 Dec, #65).", True),
("Function: P = 0.", False),
("Zero point: S = 2, P = 2, E = 2, T1 = 2 and T2 + T3 + T4 >= 4.", False),
("Patterned observer: P >= 1 and not a zero point.", False),
("Level (zero points only): Sig = 2 or Rec = 2 gives Level 2, else Level 1. Level 2 band from M: 0-1 low, 2-3 middle, 4 high.", False),
("Brightness (States tab): 3 awake, 2 dim, 1 dimmest, 0 paused (while alive, #106) or out (death: stored thread and ability to restart observing irreversibly lost). Never changes the structural verdict.", False),
("", False),
("Criteria", True),
("S storage | P pattern (learning) | E emotion weight (0 none, 1 local response tied to one behaviour, 2 whole-system state shifting many behaviours or memory) | T1 threshold marker (self-loop noticed and used) | T2 trigger variety | T3 competing patterns | T4 inner triggers | Sig Level 2 entry signal | Rec help aimed at past helpers (second door to Level 2) | M Level 2 markers: (a) others as extension of self, (b) learning to learn, (c) reach beyond the present, (d) large or combinable signal set", False),
("Evidence grades: A replicated, B one solid study, C contested or anecdotal.", False),
("The Evidence tab says how each source was checked. Numbers such as #65 refer to the author's internal decision log.", False),
]
for i,(t,b) in enumerate(lines,1):
    c = ws.cell(i,1,t); c.font = Font(bold=b, size=13 if i==1 else 11); c.alignment = Alignment(wrap_text=True)
ws.column_dimensions["A"].width = 140

# Matrix
mx = wb.create_sheet("Matrix")
cols = ["#","System","Group","Stage"] + CRIT + ["Wiring T2+T3+T4 (low)","Wiring (high)","Verdict","Firm or provisional","Verdict if untested criteria pass","Level","Author's call","Rules vs author","Deciding tests","Evidence grades","Note"]
for j,c in enumerate(cols,1):
    cell = mx.cell(1,j,c); cell.font = H; cell.fill = hdrfill; cell.alignment = wrap
# helper columns start after visible
helper0 = len(cols)+2
hl = {}
for k_i,k in enumerate(CRIT):
    hl[k] = (helper0 + 2*k_i, helper0 + 2*k_i + 1)
    mx.cell(1, hl[k][0], k+" low").font = H; mx.cell(1, hl[k][1], k+" high").font = H
ci = {c:j for j,c in enumerate(cols,1)}
for i,(sid,name,grp,stage,sc,gr,author,note) in enumerate(SYSTEMS, 2):
    r = run(sc)
    mx.cell(i,1,i-1); mx.cell(i,2,name); mx.cell(i,3,grp); mx.cell(i,4,stage)
    for k in CRIT:
        mx.cell(i, ci[k], sc[k]).alignment = Alignment(horizontal="center")
        src = f"{L(ci[k])}{i}"
        lo, hi = hl[k]
        mx.cell(i, lo, f'=IF({src}="NT",0,IF({src}="1?",1,{src}))')
        mx.cell(i, hi, f'=IF({src}="NT",2,IF({src}="1?",2,{src}))')
    g = lambda k,w: f"{L(hl[k][0 if w=='lo' else 1])}{i}"
    for w,col in (("lo","Wiring T2+T3+T4 (low)"),("hi","Wiring (high)")):
        mx.cell(i, ci[col], f"={g('T2',w)}+{g('T3',w)}+{g('T4',w)}")
    def vf(w): return f'IF({g("P",w)}=0,"Function",IF(AND({g("S",w)}=2,{g("P",w)}=2,{g("E",w)}=2,{g("T1",w)}=2,{g("T2",w)}+{g("T3",w)}+{g("T4",w)}>=4),"Zero point","Patterned observer"))'
    V = f"{L(ci['Verdict'])}{i}"; VH = f"{L(ci['Verdict if untested criteria pass'])}{i}"
    mx.cell(i, ci["Verdict"], "="+vf("lo"))
    mx.cell(i, ci["Verdict if untested criteria pass"], "="+vf("hi"))
    mx.cell(i, ci["Firm or provisional"], f'=IF({V}={VH},"Firm","Provisional")')
    Mc = f"{L(ci['M'])}{i}"
    band = f'"Level 2 ("&IF({Mc}<=1,"low",IF({Mc}<=3,"middle","high"))&")"'
    mx.cell(i, ci["Level"], f'=IF({V}="Zero point",IF(OR({g("Sig","lo")}=2,{g("Rec","lo")}=2),{band},"Level 1")&IF(OR({g("Sig","lo")}=2,{g("Rec","lo")}=2)<>OR({g("Sig","hi")}=2,{g("Rec","hi")}=2)," (provisional)",""),"")')
    mx.cell(i, ci["Author's call"], author)
    mx.cell(i, ci["Rules vs author"], AGREE.get(sid, "No call yet (prediction)"))
    mx.cell(i, ci["Deciding tests"], DECIDE.get(sid, ""))
    mx.cell(i, ci["Evidence grades"], ", ".join(f"{k} {v}" for k,v in gr.items()))
    mx.cell(i, ci["Note"], note)
    for j in range(1,len(cols)+1): mx.cell(i,j).alignment = Alignment(wrap_text=True, vertical="top", horizontal=mx.cell(i,j).alignment.horizontal)
widths = {"#":4,"System":30,"Group":14,"Stage":14,"Wiring T2+T3+T4 (low)":10,"Wiring (high)":9,"Verdict":18,"Firm or provisional":12,"Verdict if untested criteria pass":18,"Level":22,"Author's call":30,"Rules vs author":20,"Deciding tests":50,"Evidence grades":18,"Note":40}
for c,j in ci.items(): mx.column_dimensions[L(j)].width = widths.get(c,6)
for k in CRIT:
    for h in hl[k]: mx.column_dimensions[L(h)].hidden = True
mx.freeze_panes = "C2"
last = len(SYSTEMS)+1
rng = f"A2:{L(len(cols))}{last}"
mx.conditional_formatting.add(rng, FormulaRule(formula=[f'ISNUMBER(SEARCH("DIFFERS",${L(ci["Rules vs author"])}2))'], fill=PatternFill("solid", fgColor="FDE2E1")))
mx.conditional_formatting.add(rng, FormulaRule(formula=[f'${L(ci["Verdict"])}2="Zero point"'], fill=PatternFill("solid", fgColor="E3F1E6")))

# Evidence
ev = wb.create_sheet("Evidence")
ecols = ["System","Experiment","Setup (steps)","Result","Scores it supports","Citation","Check status"]
for j,c in enumerate(ecols,1):
    cell = ev.cell(1,j,c); cell.font = H; cell.fill = hdrfill
names = {s[0]: s[1] for s in SYSTEMS}
for i,(sid,exp,setup,res,crit,cit,st) in enumerate(EVIDENCE,2):
    for j,v in enumerate([names[sid],exp,setup.replace(" 2. ","\n2. ").replace(" 3. ","\n3. "),res,crit,cit,st],1):
        ev.cell(i,j,v).alignment = wrap
for j,w in enumerate([26,26,60,55,16,40,18],1): ev.column_dimensions[L(j)].width = w
ev.freeze_panes = "B2"

# States
stt = wb.create_sheet("States")
for j,c in enumerate(["State","Brightness (0-3)","Evidence","Author's call"],1):
    cell = stt.cell(1,j,c); cell.font = H; cell.fill = hdrfill
for i,row in enumerate(STATES,2):
    for j,v in enumerate(row,1): stt.cell(i,j,v).alignment = wrap
for j,w in enumerate([34,14,90,34],1): stt.column_dimensions[L(j)].width = w


from sheetlib import add_matrix
from build_machines import EXTRA_M, gate
from machines import MACHINES
from holdout_pre_search import HOLDOUT
from holdout import HOLDOUT as HOLDOUT_POST
_post = {h[0]: h for h in HOLDOUT_POST}
def post(h):
    p = _post[h[0]]
    if p[4] == h[4]: return ""
    return "POST-TEST UPDATE (search made after results were seen; not part of the test): " + res(p) + " - " + p[8]
add_matrix(wb, "Machines", MACHINES, EXTRA_M)
def res(h):
    r = run(h[4]); lo, hi = r['verdict'], r['if_tested']
    if h[6].startswith('Conscious'):
        return 'HIT' if lo == hi == 'Zero point' else ('MISS' if 'Zero point' not in (lo, hi) else 'Provisional (not a hit)')
    return 'HIT' if 'Zero point' not in (lo, hi) else ('MISS' if lo == hi == 'Zero point' else 'Provisional (not a hit)')
EXTRA_H = [("Tier", lambda h: h[3], 14), ("Accepted status (written before scoring)", lambda h: h[6], 18), ("Strength", lambda h: h[7], 8),
           ("Result", res, 16), ("Decided by", gate, 26), ("Note", lambda h: h[8], 60), ("Post-test update", post, 50)]
add_matrix(wb, "Hold-out", HOLDOUT, EXTRA_H)
hs = wb.create_sheet("Hold-out states")
from holdout_states import HSTATES
for j,c in enumerate(["State","Accepted status (written before scoring)","Strength","Can rules v4 score it?","Theory's stance (author's earlier answers)","Fit"],1):
    hs.cell(1,j,c).font = H
for i,row in enumerate(HSTATES,2):
    for j,v in enumerate(row,1): hs.cell(i,j,v).alignment = wrap
for j,w in enumerate([34,40,8,24,60,16],1): hs.column_dimensions[L(j)].width = w
wb.save("../data/alphapraxis-scoring-matrix-v4d.xlsx")
print("saved", len(SYSTEMS), "systems", len(EVIDENCE), "experiments")
