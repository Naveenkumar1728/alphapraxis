"""Consistency simulation for the Alphapraxis formal model (paper section 4).
Parameters are hand-chosen for illustration; nothing here is fitted to data.
Run: python3 simulate.py  -> fig6-simulation.png, printed checks."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
rng = np.random.default_rng(1)
BLUE, OR, AQ, INK, SEC = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.spines.top":False,"axes.spines.right":False,
  "axes.edgecolor":"#c8c8c8","xtick.color":SEC,"ytick.color":SEC,"axes.labelcolor":SEC,"axes.titlesize":10,
  "axes.titleweight":"bold","axes.titlelocation":"left","lines.linewidth":2})

# Eq 4: strength of a stored line over recalls
def strength(e, n=12, eta=.12, lam=4., s0=0.):
    s=[s0]
    for _ in range(n): s.append(s[-1]+min(1,eta*(1+lam*e))*(1-s[-1]))
    return np.array(s)
# Eq 5: drift of the stored path towards the lived path; a spike raises the rate
# (the stored path itself guides the use, so the present bends it only by a share w)
def drift(targets, a0=.1, a1=.8, theta=1.2, g0=1., w=.5):
    g=[g0]
    for y in targets:
        d=w*(y-g[-1]); g.append(g[-1]+(a1 if abs(d)>theta else a0)*d)
    return np.array(g)
# Eq 8: felt ownership follows confirmations whose mean is real ownership rho
def felt(rho, phi0, n, alpha, rng):
    p=[phi0]
    for q in rng.random(n)<rho: p.append(p[-1]+alpha*(q-p[-1]))
    return np.array(p)
# Eq 9-10: recent disorder D, relief v, boredom q, self band B
def band(C, phi, mu=.05, Dstar=.15, D0=.2, B0=.35, b1=.35, b2=.6, b3=1.2, k=.15):
    D,B=D0,B0; out=[]
    for c in C:
        v=D-(1-c); D+=mu*((1-c)-D); q=max(0,Dstar-D)
        B+=k*(np.clip(B0+b1*phi*c-b2*D+b3*q,0,1)-B); out.append((D,v,q,B))
    return np.array(out).T
# Eq 11: self-loop; the gain of the loop is inverted at step n0
def loop(eta, n0=100, n=400, sig=.1, rng=rng, runs=300):
    E=np.zeros(n)
    for _ in range(runs):
        gh=1.
        for t in range(n):
            g=1. if t<n0 else -1.; a=rng.normal(); o=g*a+rng.normal(0,sig)
            err=o-gh*a; E[t]+=err**2; gh+=eta*err*a
    return np.sqrt(E/runs)
# Eq 13: stored thread as an associative (Hopfield) store: pause, then restart from a partial cue
def recall_after(frac_lost, N=200, K=8, runs=30, rng=rng):
    r=[]
    for _ in range(runs):
        P=rng.choice([-1,1],(K,N)); W=P.T@P/N; np.fill_diagonal(W,0)
        x=np.zeros(N)
        for _ in range(50): x=np.sign(W@x)       # the pause: no input, activity stays exactly zero
        assert not x.any()
        W2=W*(rng.random((N,N))>=frac_lost)
        x=P[0]*(rng.random(N)<.6)                 # cue: about 60% of one stored pattern
        for _ in range(20): x=np.sign(W2@x+1e-9*rng.normal(size=N))
        r.append(x@P[0]/N)
    return np.mean(r)

fig,ax=plt.subplots(2,3,figsize=(11,6.4)); a=ax.ravel()
lo,hi=strength(.1),strength(.9)
a[0].plot(hi,color=OR); a[0].plot(lo,color=BLUE)
a[0].text(4.6,.99-.10+.02,"high emotion weight",color=INK); a[0].text(5.6,.52,"low emotion weight",color=INK)
a[0].set(title="A  Strengthening",xlabel="recalls",ylabel="pattern strength",ylim=(0,1.05))
t1=np.concatenate([np.linspace(1,.2,60)]); t2=t1.copy(); t2[20]=-3
d1,d2=drift(t1),drift(t2)
a[1].plot(d2,color=OR); a[1].plot(d1,color=BLUE); a[1].axhline(0,color="#c8c8c8",lw=1)
a[1].text(27,.90,"small changes only",color=INK); a[1].text(24.5,-.66,"one sudden spike",color=INK)
a[1].set(title="B  Drift and retuning",xlabel="uses of the pattern",ylabel="stored feeling (+ / −)")
n=200; R=np.random.default_rng(3)
over=np.array([felt(.1,.9,n,.03,R) for _ in range(500)]); mast=np.array([felt(.85,.9,n,.03,R) for _ in range(500)])
a[2].plot(mast.mean(0),color=BLUE); a[2].plot(over.mean(0),color=OR)
a[2].text(70,.92,"mastery (real 0.85)",color=INK); a[2].text(70,.27,"overconfidence (real 0.10)",color=INK)
a[2].set(title="C  Felt ownership",xlabel="outcomes observed",ylabel="felt ownership",ylim=(0,1.05))
Q=60; stress=np.r_[np.full(40,.35),np.ones(Q)]; calm=np.r_[np.full(40,.95),np.ones(Q)]
S,Cq=band(stress,.6),band(calm,.6); x=np.arange(-40,Q)
a[3].plot(x,S[3],color=OR); a[3].plot(x,Cq[3],color=BLUE); a[3].axvline(0,color="#c8c8c8",lw=1)
a[3].text(-39,.05,"after stress",color=INK); a[3].text(-38,.64,"after a quiet spell",color=INK); a[3].text(1.5,.04,"quiet period starts",color=SEC,fontsize=8)
a[3].set(title="D  Self band in the same quiet",xlabel="time",ylabel="band width",ylim=(0,1.0))
f,s,z=loop(.08),loop(.015),loop(0.)
for y,c in ((z,AQ),(s,OR),(f,BLUE)): a[4].plot(y,color=c)
a[4].text(210,2.28,"cannot relearn",color=INK); a[4].text(175,.95,"slow relearning",color=INK); a[4].text(150,.17,"normal",color=INK)
a[4].set(title="E  Self-loop inverted at step 100",xlabel="own actions",ylabel="prediction error",ylim=(0,2.5))
fr=np.linspace(0,1,21); rc=[recall_after(q) for q in fr]
a[5].plot(fr*100,rc,color=BLUE); a[5].plot([0],[rc[0]],"o",color=BLUE,ms=8)
a[5].text(3,.93,"pause only:\nmemory returns",color=INK,va="top")
a[5].set(title="F  Restart after a pause",xlabel="stored connections lost (%)",ylabel="recall accuracy",ylim=(0,1.08))
plt.tight_layout(w_pad=2.2,h_pad=2.2); plt.savefig("figures/fig6-simulation.png",dpi=200); plt.close()

# Figures 1-5 and 7 are drawn by figures.py

print("A uses to reach strength .5: low",np.argmax(lo>=.5),"high",np.argmax(hi>=.5))
print("B end value: gradual %.2f spike %.2f; jump at spike %.2f; largest gradual step %.3f"%(d1[-1],d2[-1],abs(d2[21]-d2[20]),np.abs(np.diff(d1)).max()))
print("C overconfidence after 50/200: %.2f %.2f; theory %.2f %.2f; mastery %.2f"%(over[:,50].mean(),over[:,200].mean(),.1+.8*.97**50,.1+.8*.97**200,mast[:,200].mean()))
print("D relief at quiet start: stress %.2f quiet %.2f; boredom starts at t=%d vs %d; formula %.1f"%(S[1][40],Cq[1][40],np.argmax(S[2][40:]>0),np.argmax(Cq[2][40:]>0),np.log(S[0][39]/.15)/-np.log(.95)))
def rec(e): pre=e[50:100].mean(); return next((i for i in range(100,380) if e[i:i+20].mean()<1.1*pre+.05),None)
print("E steps to recover: normal",rec(f)and rec(f)-100,"slow",rec(s)and rec(s)-100,"none",rec(z))
print("F recall at 0/50/80/100%% lost: %.2f %.2f %.2f %.2f"%(rc[0],rc[10],rc[16],rc[20]))
# robustness: random parameters
G=np.random.default_rng(7); N=2000; k=np.zeros(5); m=0
for _ in range(N):
    eta,lam=G.uniform(.02,.2),G.uniform(.5,8); k[0]+=strength(.9,5,eta,lam)[-1]>strength(.1,5,eta,lam)[-1]
    mu,Ds=G.uniform(.02,.15),G.uniform(.08,.3)
    kw=dict(mu=mu,Dstar=Ds,b1=G.uniform(.1,.6),b2=G.uniform(.2,1),b3=G.uniform(.5,2),k=G.uniform(.05,.3))
    A,Bb=band(stress,.6,**kw),band(calm,.6,**kw)
    k[1]+=A[1][40]>Bb[1][40]; k[2]+=np.argmax(A[2][40:]>0) >= np.argmax(Bb[2][40:]>0) if A[2][40:].any() else 1
    k[3]+=A[3][39]<Bb[3][39]
    al=G.uniform(.01,.2); o=.1+.8*(1-al)**300; k[4]+=o<.85
print("Robustness over %d random settings (%%): emotion speeds storage, relief larger after stress, boredom later after stress, band narrower after stress, overconfidence ends below mastery ="%N,k/N*100)
