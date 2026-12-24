# Hold-out reference list (written BEFORE any scoring), 23 Dec 2026
Rules frozen beforehand: rules-v4-frozen/RULES-v4.txt (sha256 0ccb35b3...). The scorer (Claude) knows the theory, so this is not blind.
Each entry: accepted status (outside the theory), source, strength.
Strength codes: R = report-based (person says so, now or later); CF = command-following without speech; CC = clinical consensus; DECL = declaration (NY 2024 "strong scientific support" for mammals and birds); WH = widely held view, no formal statement; DISP = disputed (listed, not counted).
Counting rule (fixed now): accepted conscious -> HIT if firm zero point, MISS if firm non-zero point, PROVISIONAL otherwise. Accepted not conscious -> HIT if both runs give a non-zero point (function or PO), MISS if firm zero point, PROVISIONAL otherwise. Provisionals are not hits.

## Tier A: human, report-based
A1 Cerebellar agenesis (adult woman, Yu et al. 2015 Brain 138:e353) - CONSCIOUS - R
A2 Adult after childhood hemispherectomy (Kliemann et al. 2019 Cell Reports 29:2398) - CONSCIOUS - R
A3 Clive Wearing, dense amnesia after encephalitis (Wilson & Wearing 1995; Wilson, Kopelman & Kapur 2008 Neuropsych Rehab) - CONSCIOUS - R
A4 Patient E.P., near-total medial temporal lobe loss (Bayley & Squire; Bayley, Frascino & Squire 2005 Nature 436:550) - CONSCIOUS - R
A5 Visual form agnosia, patient D.F. (Goodale, Milner et al. 1991 Nature 349:154) - CONSCIOUS - R
A6 Congenital insensitivity to pain (SCN9A; Cox et al. 2006 Nature 444:894) - CONSCIOUS - R
A7 Covert awareness in a patient diagnosed vegetative (Owen et al. 2006 Science 313:1402; Monti et al. 2010 NEJM) - CONSCIOUS - CF
A8 Lower spinal cord below a complete spinal cord injury, as a part (ISNCSCI, AIS A; Kirshblum et al. 2011 J Spinal Cord Med) - NOT CONSCIOUS (no sensation reported from it) - R

## Tier B: human, clinical consensus without report
B1 Unresponsive wakefulness syndrome, no command following on any test (Laureys et al. 2010 BMC Med; Multi-Society Task Force 1994 NEJM) - NOT CONSCIOUS - CC (contested: covert awareness in about 15-20%)
B2 Brain death on a ventilator (Greer et al. 2020 JAMA, World Brain Death Project) - NOT CONSCIOUS - CC
B3 Global aphasia after stroke - CONSCIOUS - CC
B4 Infant at about 3 months (Bayne et al. 2023 Trends Cogn Sci "consciousness in the cradle") - CONSCIOUS - CC
B5 Anencephaly newborn (Shewmon et al. 1999) - DISP, not counted
B6 Akinetic mutism - DISP, not counted

## Tier C: animals, declaration label (consensus only, counted separately)
C1 Rhesus macaque - CONSCIOUS - DECL
C2 Domestic pig - CONSCIOUS - DECL
C3 Domestic cat - CONSCIOUS - DECL
C4 Horse - CONSCIOUS - DECL
C5 Sheep - CONSCIOUS - DECL
C6 Common marmoset - CONSCIOUS - DECL
C7 Eurasian magpie - CONSCIOUS - DECL
C8 Kea parrot - CONSCIOUS - DECL
C9 Zebra finch - CONSCIOUS - DECL

## Tier D: widely held "not conscious" (no formal statement)
D1 Venus flytrap (Hedrich & Neher 2018 Trends Plant Sci) - NOT CONSCIOUS - WH
D2 Paramecium - NOT CONSCIOUS - WH
D3 Frozen image-classifier network (e.g. ResNet) - NOT CONSCIOUS - WH

## States (v4 has structural criteria only; it is expected that v4 cannot score these, reported separately)
S1 Propofol anaesthesia, no recall - clinically UNCONSCIOUS (CC); but dream-like reports on immediate waking in many (Sanders et al. 2017 Anesthesiology; Radek et al. 2018) - DISP
S2 Intraoperative awareness with recall (~1-2 per 1,000; Sebel 2004) - CONSCIOUS - R
S3 NREM awakening with "no experience" report (Siclari et al. 2017 Nat Neurosci 20:872) - NOT CONSCIOUS at that moment - R
S4 NREM or REM awakening with dream report (Siclari 2017) - CONSCIOUS - R
S5 Generalised tonic-clonic seizure - UNCONSCIOUS - R (no recall) + CC
S6 Focal aware seizure (ILAE 2017) - CONSCIOUS - R
S7 Focal impaired-awareness seizure (ILAE 2017) - IMPAIRED - R/CC
S8 Fainting (syncope) - UNCONSCIOUS briefly - R/CC
