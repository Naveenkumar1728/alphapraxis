# Hold-out systems (23 Dec 2026). Reference status written and hashed BEFORE scoring:
# holdout/holdout-reference.md (sha256 0e973162...)
# id, name, group, tier, scores, grades, reference status, strength, note
def D(**k):
    d = dict(S=0,P=0,E=0,T1=0,T2=0,T3=0,T4=0,Sig=0,Rec=0,M=0); d.update(k); return d
HOLDOUT = [
("A1","Cerebellar agenesis (adult woman)","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=3),dict(P="B",T1="B"),"Conscious","R",
 "Speaks, mild motor and intellectual impairment; learned and lives independently (Yu 2015). Behavioural T1 intact. NOTE: the brain map (#88-95) put the self-loop in the cerebellum; this case says the self-loop can't depend on the cerebellum alone."),
("A2","Adult after childhood hemispherectomy","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=4),dict(),"Conscious","R","High-functioning adults with half a cortex (Kliemann 2019)."),
("A3","Clive Wearing (dense amnesia)","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=1,T4=2,Sig=2,Rec="NT",M=2),dict(P="B",T3="B"),"Conscious","R","Keeps piano skill and emotional bond with his wife; diary entries 'now I am awake' are inner-triggered. Reach beyond the present lost."),
("A4","Patient E.P. (near-total medial temporal lobe loss)","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=3),dict(P="A"),"Conscious","R","Learned 8 object pairs slowly over weeks as habits without knowing he had (Bayley 2005)."),
("A5","Visual form agnosia (patient D.F.)","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=4),dict(),"Conscious","R","Cannot report a slot's orientation but posts a card into it correctly (Goodale 1991)."),
("A6","Congenital insensitivity to pain","Human (clinical)","A report",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=4),dict(),"Conscious","R","One channel missing; everything else intact."),
("A7","Covert awareness, diagnosed vegetative (Owen 2006 / Monti 2010)","Human (clinical)","A report",D(S=2,P="1?",E="NT",T1="NT",T2="NT",T3=2,T4="NT",Sig=2,Rec="NT",M="NT"),dict(T3="B",Sig="B"),"Conscious","CF",
 "Answers yes/no by imagining tennis vs walking home: picks between two learned patterns on request (T3) and uses an in-session mapping (P 1?). No body output, so T1, T2, T4 can't be tested."),
("A8","Lower spinal cord below a complete injury (as a part)","Human (body part)","A report",D(S=2,P=2,E=0,T1="NT",T2=0,T3=0,T4=0),dict(P="B"),"Not conscious","R","Spinal reflexes can be trained up or down in people with injury (Thompson & Wolpaw 2013); no whole-system state; no sensation reported."),
("B1","Unresponsive wakefulness, no command following","Human (clinical)","B clinical",D(S=2,P=2,E="1?",T1="NT",T2="NT",T3=0,T4="NT",Rec="NT"),dict(P="B",E="C"),"Not conscious (contested)","CC",
 "Some patients show trace conditioning (Bekinschtein 2009) and reflex-like emotional responses; no voluntary action, so T1 and T4 untestable."),
("B2","Brain death on a ventilator","Human (clinical)","B clinical",D(S="NT",P="NT",E=0,T1=0,T2=0,T3=0,T4=0),dict(),"Not conscious","CC","Only spinal reflexes remain; learning in them untested."),
("B3","Global aphasia after stroke","Human (clinical)","B clinical",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig=2,Rec="NT",M=3),dict(Sig="B"),"Conscious","CC","No language, but points, gestures and shows emotion."),
("B4","Infant at about 3 months","Human (development)","B clinical",D(S=2,P=2,E=2,T1=2,T2=2,T3=1,T4=1,Sig=1,M=0),dict(P="A",T1="B",T2="B",T3="C",T4="C"),"Conscious","CC",
 "Mobile-kicking learning, remembered for days (Rovee-Collier); cross-modal matching from 1 month (Meltzoff 1979)."),
("C1","Rhesus macaque","Mammal","C declaration",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=2,Sig="1?",Rec="1?",M=2),dict(E="A",T1="B",T2="A",T3="A",T4="B"),"Conscious","DECL","Mirror self-recognition after training (Chang 2017 PNAS); face-voice matching (Ghazanfar 2003); learning sets (Harlow)."),
("C2","Domestic pig","Mammal","C declaration",D(S=2,P=2,E=2,T1="1?",T2=1,T3=2,T4=2,Sig=1,Rec="NT",M=1),dict(E="A",T1="B",T4="B"),"Conscious","DECL","Used a mirror to find hidden food (Broom 2009); joystick-cursor game (Croney 2021), re-adaptation not tested; episodic-like memory (Kouwenberg 2009)."),
("C3","Domestic cat","Mammal","C declaration",D(S=2,P=2,E=2,T1="NT",T2=2,T3=2,T4=1,Sig="1?",Rec="NT",M=1),dict(E="A",T2="B",T4="B"),"Conscious","DECL","Expects owner's face on hearing owner's voice (Takagi 2019); no copying or mirror evidence."),
("C4","Horse","Mammal","C declaration",D(S=2,P=2,E=2,T1=2,T2=2,T3=2,T4=1,Sig=2,Rec="NT",M=2),dict(E="A",T1="C",T2="A",Sig="B"),"Conscious","DECL","Mirror mark test: 11 horses, more face scratching with a coloured mark than a clear one (Baragli 2021); cross-modal human recognition (Proops 2014); signals to an uninformed caretaker (Ringhofer & Yamamoto 2017)."),
("C5","Sheep","Mammal","C declaration",D(S=2,P=2,E=2,T1="NT",T2=2,T3=2,T4="NT",Sig=0,Rec="NT",M=0),dict(E="A",T2="B",T3="B"),"Conscious","DECL","Face recognition from photos for years (Kendrick 2001); reversal learning (Knolle 2017)."),
("C6","Common marmoset","Mammal","C declaration",D(S=2,P=2,E=2,T1=2,T2="NT",T3=2,T4="NT",Sig="1?",Rec="NT",M=1),dict(E="B",T1="B",T3="A"),"Conscious","DECL","Copied a demonstrator's method (hands vs mouth) to open a box (Voelkl & Huber 2000); vocal development shaped by parents' feedback."),
("C7","Eurasian magpie","Bird","C declaration",D(S=2,P=2,E="NT",T1=2,T2="NT",T3=2,T4=2,Sig=0,Rec="NT",M=1),dict(T1="C",T4="B"),"Conscious","DECL","Mirror mark test passed (Prior 2008), failed replication (Soler 2020)."),
("C8","Kea parrot","Bird","C declaration",D(S=2,P=2,E=2,T1="1?",T2="NT",T3=2,T4=2,Sig="1?",Rec="NT",M=2),dict(E="B",T3="A",T4="B"),"Conscious","DECL","Play-call contagion (Schwing 2017); statistical inference (Bastos & Taylor 2020); copying mostly emulation."),
("C9","Zebra finch","Bird","C declaration",D(S=2,P=2,E="NT",T1=2,T2="NT",T3=1,T4="NT",Sig=2,Rec="NT",M=1),dict(T1="A",Sig="B"),"Conscious","DECL","Song re-adapts when auditory feedback is altered (Leonardo & Konishi 1999); directed song to females."),
("D1","Venus flytrap","Plant","D widely held",D(S=1,P=0),dict(S="A"),"Not conscious","WH","Counts touches over ~30 s by calcium build-up; no lasting learning (Hedrich & Neher 2018)."),
("D2","Paramecium","Protist","D widely held",D(S=2,P="1?",E=0,T1=0,T2=0,T3=0,T4=0),dict(P="C"),"Not conscious","WH","Habituation shown; older conditioning claims disputed."),
("D3","Frozen image classifier (ResNet)","Machine","D widely held",D(),dict(P="A"),"Not conscious","WH","Weights fixed after training."),
]
