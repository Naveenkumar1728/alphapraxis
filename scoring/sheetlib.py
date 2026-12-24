from systems import CRIT
from score import run
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import FormulaRule
H = Font(bold=True); hdrfill = PatternFill("solid", fgColor="E8EEF7")

def add_matrix(wb, title, rows, extra):
    """rows: list of (id,name,group,stage,scores,grades,...); extra: list of (colname, fn(row)->str, width)."""
    mx = wb.create_sheet(title)
    cols = ["#","System","Group","Stage"] + CRIT + ["Wiring T2+T3+T4 (low)","Wiring (high)","Verdict","Firm or provisional","Verdict if untested criteria pass","Level","Evidence grades"] + [e[0] for e in extra]
    for j,c in enumerate(cols,1):
        cell = mx.cell(1,j,c); cell.font = H; cell.fill = hdrfill; cell.alignment = Alignment(wrap_text=True, vertical="top")
    helper0 = len(cols)+2; hl = {}
    for k_i,k in enumerate(CRIT):
        hl[k] = (helper0+2*k_i, helper0+2*k_i+1)
        mx.cell(1,hl[k][0],k+" low").font = H; mx.cell(1,hl[k][1],k+" high").font = H
    ci = {c:j for j,c in enumerate(cols,1)}
    for i,row in enumerate(rows,2):
        sid,name,grp,stage,sc,gr = row[:6]
        mx.cell(i,1,i-1); mx.cell(i,2,name); mx.cell(i,3,grp); mx.cell(i,4,stage)
        for k in CRIT:
            mx.cell(i,ci[k],sc[k]).alignment = Alignment(horizontal="center")
            src = f"{L(ci[k])}{i}"; lo,hi = hl[k]
            mx.cell(i,lo,f'=IF({src}="NT",0,IF({src}="1?",1,{src}))')
            mx.cell(i,hi,f'=IF({src}="NT",2,IF({src}="1?",2,{src}))')
        g = lambda k,w: f"{L(hl[k][0 if w=='lo' else 1])}{i}"
        for w,col in (("lo","Wiring T2+T3+T4 (low)"),("hi","Wiring (high)")):
            mx.cell(i,ci[col],f"={g('T2',w)}+{g('T3',w)}+{g('T4',w)}")
        def vf(w): return f'IF({g("P",w)}=0,"Function",IF(AND({g("S",w)}=2,{g("P",w)}=2,{g("E",w)}=2,{g("T1",w)}=2,{g("T2",w)}+{g("T3",w)}+{g("T4",w)}>=4),"Zero point","Patterned observer"))'
        V = f"{L(ci['Verdict'])}{i}"; VH = f"{L(ci['Verdict if untested criteria pass'])}{i}"
        mx.cell(i,ci["Verdict"],"="+vf("lo")); mx.cell(i,ci["Verdict if untested criteria pass"],"="+vf("hi"))
        mx.cell(i,ci["Firm or provisional"],f'=IF({V}={VH},"Firm","Provisional")')
        Mc = f"{L(ci['M'])}{i}"
        band = f'"Level 2 ("&IF({Mc}<=1,"low",IF({Mc}<=3,"middle","high"))&")"'
        mx.cell(i,ci["Level"],f'=IF({V}="Zero point",IF(OR({g("Sig","lo")}=2,{g("Rec","lo")}=2),{band},"Level 1")&IF(OR({g("Sig","lo")}=2,{g("Rec","lo")}=2)<>OR({g("Sig","hi")}=2,{g("Rec","hi")}=2)," (provisional)",""),"")')
        mx.cell(i,ci["Evidence grades"],", ".join(f"{k} {v}" for k,v in gr.items()))
        for (cn,fn,_) in extra: mx.cell(i,ci[cn],fn(row))
        for j in range(1,len(cols)+1):
            mx.cell(i,j).alignment = Alignment(wrap_text=True, vertical="top", horizontal=mx.cell(i,j).alignment.horizontal)
    widths = {"#":4,"System":32,"Group":14,"Stage":14,"Wiring T2+T3+T4 (low)":9,"Wiring (high)":9,"Verdict":18,"Firm or provisional":12,"Verdict if untested criteria pass":18,"Level":20,"Evidence grades":16}
    for c,j in ci.items(): mx.column_dimensions[L(j)].width = widths.get(c, 6)
    for (cn,_,w) in extra: mx.column_dimensions[L(ci[cn])].width = w
    for k in CRIT:
        for h in hl[k]: mx.column_dimensions[L(h)].hidden = True
    mx.freeze_panes = "C2"
    rng = f"A2:{L(len(cols))}{len(rows)+1}"
    mx.conditional_formatting.add(rng, FormulaRule(formula=[f'${L(ci["Verdict"])}2="Zero point"'], fill=PatternFill("solid", fgColor="E3F1E6")))
    return mx, ci
