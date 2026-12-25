# Conceptual figures for the paper (Figures 1-5 and 7). Figure 6 comes from simulate.py.
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Ellipse
from matplotlib.collections import LineCollection
plt.rcParams.update({"font.family":"Inter","font.size":10})
INK,SEC,LINE="#1c1c1c","#5f5f5f","#b9b9b9"
BLUE,GOLD="#1f6fd6","#e0a100"
PIPE=[("inner mind",.5,"#2e9e55"),("body",1.0,"#c9a400"),("variables",1.5,"#e07b1a"),("cosmic",2.0,"#d64545")]
def save(f,n): f.savefig("figures/"+n,dpi=200,facecolor="white",bbox_inches="tight",pad_inches=.12); plt.close(f)
def box(ax,x,y,w,h,t,fc="white",ec=SEC,fs=10,bold=False,color=INK,lw=1.2,ls="-"):
    ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle="round,pad=0,rounding_size=.09",fc=fc,ec=ec,lw=lw,ls=ls,zorder=3))
    ax.text(x,y,t,ha="center",va="center",fontsize=fs,color=color,weight="semibold" if bold else "normal",zorder=4,linespacing=1.15)
def arr(ax,a,b,c=SEC,lw=1.5,rad=0,ls="-"):
    ax.annotate("",b,a,arrowprops=dict(arrowstyle="-|>",color=c,lw=lw,ls=ls,shrinkA=0,shrinkB=0,mutation_scale=13,connectionstyle=f"arc3,rad={rad}"),zorder=2)

# ---------- Figure 1: thread and sleeve, seen as in the interactive demo ----------
YAW,PIT,CAM=.50,.20,17.
def pr(x,y,z):
    x,y,z=np.broadcast_arrays(np.asarray(x,float),y,z)
    X=x*np.cos(YAW)-z*np.sin(YAW); Z=x*np.sin(YAW)+z*np.cos(YAW)
    Y=y*np.cos(PIT)+Z*np.sin(PIT); D=-y*np.sin(PIT)+Z*np.cos(PIT)
    f=CAM/(CAM+D*-1); return X*f,Y*f
th=np.linspace(0,2*np.pi,121)
def ring(ax,x,r,c,lw,a,cy=0,cz=0,z=2): ax.plot(*pr(x,cy+r*np.cos(th),cz+r*np.sin(th)),color=c,lw=lw,alpha=a,zorder=z,solid_capstyle="round")
f=plt.figure(figsize=(10.4,8.1)); ax=f.add_axes([0,.41,1,.59]); bx=f.add_axes([.1,0,.8,.33])
L=11.; n=1500; T=np.linspace(-L,0,n)
sp=np.exp(-((T+4.4)/.42)**2)
y=.27*np.sin(1.5*T+.4)+.12*np.sin(3.7*T)-1.55*sp; z=.24*np.cos(1.2*T)+.10*np.sin(3.1*T)+.35*sp
R=.62+.09*np.sin(.7*T+1)-.33*np.exp(-((T+3.3)/.85)**2)
for nm,r,c in PIPE:
    for a in np.linspace(0,2*np.pi,8,endpoint=False): ax.plot(*pr([-L,0],r*np.cos(a),r*np.sin(a)),color=c,lw=.7,alpha=.30,zorder=1)
    for x in np.linspace(-L,0,10)[:-1]: ring(ax,x,r,c,.7,.16,z=1)
    ring(ax,0,r,c,1.7,.95,z=6)
# continuous sleeve: a surface made of one ring per dot
for i in range(0,n-1,3):
    xs,ys=pr(T[i],R[i]*np.cos(th),R[i]*np.sin(th)); ax.plot(xs,ys,color=GOLD,lw=1.5,alpha=.085,zorder=2)
for a in np.linspace(0,2*np.pi,12,endpoint=False): ax.plot(*pr(T,R*np.cos(a),R*np.sin(a)),color=GOLD,lw=.8,alpha=.45,zorder=3)
ring(ax,0,R[-1],GOLD,2.4,1,z=7)
tx,ty=pr(T,y,z); # no string between them: beads placed side by side are the line
s=np.r_[0,np.cumsum(np.hypot(np.diff(tx),np.diff(ty)))]; sb=np.arange(s[-1]-.2,0,-.098)[::-1]
ax.scatter(np.interp(sb,s,tx),np.interp(sb,s,ty),s=36,c=BLUE,ec="white",lw=.55,zorder=5)
# the three axes, meeting at the present moment
AX="#6f6f6f"
def axis(p,q,lab,off,ha="center"):
    p,q=(tuple(map(float,pr(*v))) for v in (p,q)); ax.annotate("",q,p,annotation_clip=False,arrowprops=dict(arrowstyle="-|>",color=AX,lw=1.4,mutation_scale=14,shrinkA=0,shrinkB=0),zorder=4); ax.plot(*zip(p,q),alpha=0)
    ax.text(q[0]+off[0],q[1]+off[1],lab,color=AX,fontsize=12.3,ha=ha,va="center",weight="semibold")
axis((-L-.6,0,0),(2.1,0,0),"time",(.12,.1),"left"); axis((0,-2.3,0),(0,2.75,0),"state A",(0,.2)); axis((0,0,2.6),(0,0,-3.1),"state B",(.12,0),"left")
for v in (-2,-1,1,2):
    for p,q in (((-.09,v,0),(.09,v,0)),((-.09,0,v),(.09,0,v))): ax.plot(*np.array([tuple(map(float,pr(*p))),tuple(map(float,pr(*q)))]).T,color=AX,lw=1.1,zorder=4)
for x in range(-10,0,2): ax.plot(*np.array([tuple(map(float,pr(x,-.1,0))),tuple(map(float,pr(x,.1,0)))]).T,color=AX,lw=1.1,zorder=4)
ax.plot(tx[-1],ty[-1],"o",color=INK,ms=10,zorder=9)
def note(p,t,s,ha="center",c=INK,va="center"): ax.annotate(s,p,t,ha=ha,va=va,fontsize=12.3,color=c,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8,shrinkB=1),zorder=10)
def at(t): return np.argmin(abs(T-t))
def edge(t,s): i=at(t); return tuple(map(float,pr(T[i],s*R[i],0)))
i=at(-9.05); note((tx[i],ty[i]),(-8.6,-2.85),"the thread: zero points,\none after another")
note(edge(-7.6,1),(-8.3,1.15),"self band: a continuous sleeve",c="#9a6f00")
i=at(-4.4); note((tx[i],ty[i]),(-4.6,-2.75),"sudden spike\nleaves the sleeve")
note(edge(-3.3,-1),(-1.9,-2.7),"sleeve narrows\nafter chaos",c="#9a6f00")
note((tx[-1],ty[-1]),(1.3,-2.55),"zero point (now)",ha="center")
for (nm,r,c),lab in zip(PIPE,PIPE):
    p=pr(0,r*np.cos(.62),-r*np.sin(.62)); q=(2.45,.95+.5*PIPE.index((nm,r,c)))
    ax.annotate(nm,(float(p[0]),float(p[1])),q,fontsize=12,color=c,va="center",ha="left",weight="semibold",arrowprops=dict(arrowstyle="-",color=c,lw=.7),zorder=10)
a0,a1=pr(-L,-2.35,0),pr(-1.2,-2.35,0)
ax.set_aspect("equal"); ax.axis("off")
ax.text(.0,1.0,"a",transform=ax.transAxes,weight="bold",fontsize=14,va="top"); 
# zoom
m=15; d=.3; xs=np.arange(m)*d; yv=.26*np.sin(1.75*xs+.35); rk=.9+.05*np.sin(1.1*xs)
bx.fill_between(xs,-rk,rk,color=GOLD,alpha=.13,lw=0)
for k,(x,r_,v) in enumerate(zip(xs,rk,yv)):
    bx.add_patch(Ellipse((x,0),.42,2*r_,fc="none",ec=GOLD,lw=1.3,alpha=.8)); bx.add_patch(Circle((x,v),.157,fc=INK if k==m-1 else BLUE,ec="white",lw=.9,zorder=5))
bx.annotate("each bead is the zero point\nat one moment",(xs[3],yv[3]),(.2,1.6),ha="center",fontsize=12.3,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8),zorder=6)
bx.annotate("each bead has\nits own ring",(xs[11]+.1,rk[11]*.88),(3.9,1.6),ha="center",fontsize=12.3,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8))
bx.annotate("now",(xs[-1]+.15,yv[-1]),(5.1,yv[-1]),ha="left",va="center",fontsize=12.3,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8))
bx.text(xs[7],-1.16,"No string joins them. The beads themselves form the line,\nand their rings form the sleeve.",ha="center",va="top",fontsize=12.3)
bx.set_xlim(-2.6,6.3); bx.set_ylim(-1.6,2.2); bx.set_aspect("equal"); bx.axis("off"); bx.text(0,1,"b",transform=bx.transAxes,weight="bold",fontsize=14,va="top"); bx.text(.035,.42,"zoomed in",transform=bx.transAxes,color=SEC,va="center",fontsize=12.3)
save(f,"fig1-thread.png")

# ---------- Figure 2: recall wiring at the zero point ----------
f=plt.figure(figsize=(9.6,9.3)); ax=f.add_axes([0,.38,1,.62]); bx=f.add_axes([0,0,1,.36]); rng=np.random.default_rng(4)
for nm,r,c in PIPE[::-1]:
    ax.add_patch(Circle((0,0),r,fc=c,alpha=.055,ec="none")); ax.add_patch(Circle((0,0),r,fc="none",ec=c,lw=1.5,alpha=.85))
for nm,r,c in PIPE: ax.text(0,-(r-.17),nm,color=c,ha="center",va="center",fontsize=11,weight="semibold",zorder=8,bbox=dict(fc="white",ec="none",pad=1.2,alpha=.85))
N=[]
for k,(r0,r1) in enumerate([(.2,.44),(.58,.92),(1.08,1.42),(1.58,1.9)]):
    m=[5,8,11,13][k]
    for j in range(m):
        a=2*np.pi*(j+.35*rng.random())/m+.4*k; r=rng.uniform(r0,r1); N.append((r*np.cos(a),r*np.sin(a)))
N=np.array([p for p in N if not(abs(p[0])<.36 and p[1]<-.2)])
E=set()
for i,p in enumerate(N):
    d=np.hypot(*(N-p).T); [E.add(tuple(sorted((i,int(j))))) for j in np.argsort(d)[1:4]]
ax.add_collection(LineCollection([[N[i],N[j]] for i,j in E],colors="#9a9a9a",lw=.7,alpha=.6)); ax.plot(*N.T,"o",color="#8d8d8d",ms=4)
A,B,H=N[np.argmin(np.hypot(N[:,0]+1.45,N[:,1]-.85))],N[np.argmin(np.hypot(N[:,0]-.72,N[:,1]-.35))],None
def patt(x0,y0,c,fn,lab,w,sub):
    u=np.linspace(0,1,120); ax.plot(x0+1.35*u,y0+.26*fn(u),color=c,lw=w,solid_capstyle="round"); ax.text(x0+.67,y0+.43,lab,ha="center",color=INK,fontsize=12.3,weight="semibold"); ax.text(x0+.67,y0-.44,sub,ha="center",va="center",color=SEC,fontsize=11)
patt(2.75,1.05,"#8a5bd6",lambda u:np.sin(np.pi*u)*np.sin(3*np.pi*u+.4),"pattern 1",5,"strong: fires")
patt(2.75,-.65,"#2aa198",lambda u:.8*np.sin(2*np.pi*u),"pattern 2",2,"weaker: competes")
ax.plot(0,0,"o",color=INK,ms=12,zorder=9)
ax.plot(*A,"o",color="#d64545",ms=11,zorder=9)
way=[A,N[np.argmin(np.hypot(N[:,0]+.7,N[:,1]-.5))],(0,0)]
ax.plot(*np.array(way).T,color="#d64545",lw=2.2,zorder=7)
arr(ax,(.09,.05),(2.68,1.08),"#8a5bd6",2.4,-.12); arr(ax,(.09,-.03),(2.68,-.62),"#2aa198",1.4,.10,)
ax.annotate("1. a trigger is observed",A,(-2.75,2.25),ha="center",fontsize=12.3,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8))
ax.annotate("2. it reaches the\nzero point (now)",(-.05,.04),(-3.0,-1.5),ha="center",va="center",fontsize=12.3,arrowprops=dict(arrowstyle="-",color=SEC,lw=.8),zorder=10)
ax.text(3.42,1.98,"3. the wiring leads to stored\npatterns, and one is chosen",ha="center",fontsize=12.3)
ax.set_xlim(-4.1,4.8); ax.set_ylim(-2.15,2.65); ax.set_aspect("equal"); ax.axis("off"); ax.text(0,1,"a",transform=ax.transAxes,weight="bold",fontsize=14,va="top")
# b: step 4, the zero point follows the pattern that fired
V="#8a5bd6"; u=np.linspace(0,1,600); px=.3+7.6*u; base=lambda u:.62*np.sin(np.pi*u)**.6*np.sin(3*np.pi*u+.4); py=base(u)
bx.plot(px,py,color=V,lw=15,alpha=.20,solid_capstyle="round",zorder=1)
qy=py+.13*np.sin(2*np.pi*u*1.4)*u   # the present bends the path a little
s=np.r_[0,np.cumsum(np.hypot(np.diff(px),np.diff(qy)))]; e=np.interp(.66,u,s); sb=np.arange(e,-.01,-.155)
X,Yq=np.interp(sb,s,px),np.interp(sb,s,qy)
bx.scatter(X[1:],Yq[1:],s=95,c=BLUE,ec="white",lw=.9,zorder=4); bx.plot(X[0],Yq[0],"o",color=INK,ms=14,zorder=6)
w=(u>.69); bx.plot(px[w],qy[w],color=V,lw=2,ls=(0,(3,2.5)),zorder=3); bx.annotate("",(px[-1]+.12,qy[-1]),(px[-8],qy[-8]),arrowprops=dict(arrowstyle="-|>",color=V,lw=2,mutation_scale=15))
A=dict(arrowstyle="-",color=SEC,lw=.8)
bx.annotate("pattern 1, as stored",(px[95],py[95]+.1),(1.25,1.32),ha="center",fontsize=12.3,color=V,arrowprops=A)
bx.annotate("the path already lived:\neach bead is a move and\nan observation together",(X[21],Yq[21]),(2.9,-1.38),ha="center",va="center",fontsize=12.3,arrowprops=A)
bx.annotate("zero point (now)",(X[0],Yq[0]),(5.35,-1.3),ha="center",va="center",fontsize=12.3,arrowprops=A)
bx.annotate("where the pattern\npulls it next",(px[490],qy[490]),(7.55,1.2),ha="center",va="center",fontsize=12.3,arrowprops=A)
bx.text(4.25,1.62,"4. the zero point follows the chosen pattern, observing as it goes",ha="center",fontsize=12.3)
bx.set_xlim(-.5,8.7); bx.set_ylim(-1.8,1.95); bx.axis("off"); bx.text(0,1,"b",transform=bx.transAxes,weight="bold",fontsize=14,va="top"); save(f,"fig2-recall-wiring.png")

# ---------- Figure 3: two dials ----------
f,ax=plt.subplots(figsize=(7.6,5.2))
for y0,y1,t,c in ((0,.3,"Level 1\nintuitive","#f3f6fb"),(.3,.82,"Level 2\nactive","#e6eefa"),(.82,1.05,"Level 3\nmetacognitive","#d6e4f7")):
    ax.axhspan(y0,y1,color=c,lw=0); ax.text(1.075,(y0+y1)/2,t,va="center",fontsize=10,color=SEC)
ax.plot([.13,.92],[.58,.58],color=BLUE,lw=1.2,ls=(0,(4,3)),zorder=2)
P=[(.13,.58,"deep\nsleep",0,-1),(.36,.58,"ordinary\ndream",0,-1),(.66,.58,"lucid\ndream",0,-1),(.92,.58,"awake",0,-1)]
for x,y,t,_,_ in P: ax.plot(x,y,"o",color=BLUE,ms=9,zorder=3); ax.text(x,y-.04,t,ha="center",va="top",fontsize=10)
ax.text(.51,.612,"the same adult in four states",ha="center",va="bottom",color=BLUE,fontsize=10)
ax.plot(.46,.745,"o",color=INK,ms=9); ax.text(.495,.745,"drowsy philosopher: dim, high level",va="center",fontsize=10)
ax.plot(.92,.15,"o",color=INK,ms=9); ax.text(.885,.15,"startled mouse: bright, low level",va="center",ha="right",fontsize=10)
ax.set_xlim(0,1.05); ax.set_ylim(0,1.05); ax.set_xticks([.03,1.0]); ax.set_xticklabels(["dim","bright"]); ax.set_yticks([.03,1.0]); ax.set_yticklabels(["shallow","deep"])
ax.tick_params(length=0,colors=SEC); ax.set_xlabel("Brightness (how conscious right now)",fontsize=11,color=INK); ax.set_ylabel("Level of self (depth of control over oneself)",fontsize=11,color=INK)
for s in ("top","right"): ax.spines[s].set_visible(False)
for s in ("left","bottom"): ax.spines[s].set_color(LINE)
save(f,"fig3-two-dials.png")

# ---------- Figure 4: applied, felt, noticed ----------
f,ax=plt.subplots(figsize=(10.4,5.4)); G="#eef4ff"
rows=[(4.3,"Applied","Patient T.N. walks round an\nobstacle he cannot see."),(2.45,"Felt","A person or animal\nis afraid of a noise."),(.6,"Noticed","“I am afraid.”")]
for y,t,ex in rows:
    ax.text(.0,y,t,fontsize=13,weight="bold",va="center"); 
    box(ax,2.3,y,1.15,.78,"trigger"); box(ax,4.15,y,1.25,.78,"stored\npattern",fc="#f1ecfb",ec="#8a5bd6"); box(ax,8.0,y,1.15,.78,"action"); arr(ax,(2.9,y),(3.5,y)); ax.text(8.95,y,ex,va="center",fontsize=10,color=SEC,linespacing=1.4)
def zp(y,on):
    ax.add_patch(Circle((6.1,y),.33,fc=INK if on else "white",ec=INK if on else LINE,lw=1.4,ls="-" if on else (0,(3,2)),zorder=4))
y=4.3; zp(y+.6,False); ax.text(6.1,y+1.1,"zero point: not reached",ha="center",fontsize=10,color=SEC); arr(ax,(4.8,y),(7.4,y),"#8a5bd6",2)
y=2.45; zp(y,True); arr(ax,(4.8,y),(5.74,y),"#8a5bd6",2); arr(ax,(6.46,y),(7.4,y),INK,1.5); ax.text(6.1,y+.5,"zero point: influenced",ha="center",fontsize=10)
y=.6; zp(y,True); arr(ax,(4.8,y),(5.74,y),"#8a5bd6",2); arr(ax,(6.46,y),(7.4,y),INK,1.5)
ax.annotate("",(5.86,y-.27),(6.34,y-.27),arrowprops=dict(arrowstyle="-|>",color=GOLD,lw=2.2,mutation_scale=14,connectionstyle="arc3,rad=-1.9"),zorder=5)
ax.text(6.1,y+.5,"zero point: influenced",ha="center",fontsize=10); ax.text(6.1,y-1.02,"and it observes that it is being influenced",ha="center",fontsize=10,color="#9a6f00")
for y in (3.55,1.6): ax.axhline(y,color="#e3e3e3",lw=1)
ax.set_xlim(-.1,11.6); ax.set_ylim(-.65,5.6); ax.axis("off"); save(f,"fig4-applied-felt-noticed.png")

# ---------- Figure 5: from conditions to verdict ----------
f,ax=plt.subplots(figsize=(10.6,5.3))
box(ax,1.2,3.6,2.1,.95,"Does it store\npatterns of its own?"); ax.text(1.2,2.86,"no",ha="right",color=SEC,fontsize=10); arr(ax,(1.28,3.1),(1.28,1.72)); box(ax,1.2,1.3,2.1,.8,"Function",fc="#f2f2f2",bold=True); ax.text(1.2,.72,"e.g. thermostat,\nfrozen chatbot",ha="center",va="top",fontsize=9.5,color=SEC)
arr(ax,(2.28,3.6),(3.0,3.6)); ax.text(2.62,3.7,"yes",ha="center",va="bottom",color=SEC)
ax.add_patch(FancyBboxPatch((3.05,2.35),4.15,2.5,boxstyle="round,pad=0,rounding_size=.1",fc="#f7faff",ec=BLUE,lw=1.4)); ax.text(5.12,5.02,"Four conditions, all required",ha="center",va="bottom",weight="semibold",fontsize=11)
for x,y,t in ((4.1,4.2,"C1. Learned\nstorage"),(6.15,4.2,"C2. Whole-system\nemotion"),(4.1,3.0,"C3. Self-loop that\nre-adapts"),(6.15,3.0,"C4. Rich recall\nwiring")): box(ax,x,y,1.9,.9,t,ec="#9dbce8")
arr(ax,(4.1,2.35),(4.1,1.72)); ax.text(4.2,2.03,"any one missing",va="center",color=SEC); box(ax,4.1,1.3,2.0,.8,"Patterned observer",fc="#f2f2f2",bold=True); ax.text(4.1,.72,"e.g. sea slug,\nspinal cord",ha="center",va="top",fontsize=9.5,color=SEC)
arr(ax,(6.35,2.35),(6.35,1.72),ls="--"); ax.text(6.45,2.03,"not tested yet",va="center",color=SEC); box(ax,6.45,1.3,1.95,.8,"Provisional",ls="--",bold=True); ax.text(6.45,.72,"e.g. pigeon; the deciding\ntest is named",ha="center",va="top",fontsize=9.5,color=SEC)
arr(ax,(7.2,3.6),(7.95,3.6),BLUE,2); ax.text(7.57,3.7,"all met",ha="center",va="bottom",color=BLUE)
box(ax,8.95,3.6,1.9,.95,"Zero point:\nconscious",fc=BLUE,ec=BLUE,color="white",bold=True)
ax.text(8.95,2.82,"Does it signal on purpose,\nor help past helpers?",ha="center",va="center",fontsize=9.5)
arr(ax,(8.5,2.52),(8.25,1.72)); arr(ax,(9.4,2.52),(9.65,1.72)); ax.text(8.22,2.12,"no",ha="right",color=SEC); ax.text(9.68,2.12,"yes",ha="left",color=SEC)
box(ax,8.2,1.3,1.2,.8,"Level 1",ec=BLUE); box(ax,9.7,1.3,1.2,.8,"Level 2",ec=BLUE); ax.text(8.2,.72,"e.g. fruit fly",ha="center",va="top",fontsize=9.5,color=SEC); ax.text(9.7,.72,"e.g. dog",ha="center",va="top",fontsize=9.5,color=SEC)
ax.set_xlim(0,10.4); ax.set_ylim(.1,5.4); ax.axis("off"); save(f,"fig5-conditions.png")

# ---------- Figure 7: the bee test ----------
f,ax=plt.subplots(figsize=(9.4,4.5)); O="#e07b1a"
def bee(x,y,s=1,flip=1):
    for dx in (-.05,.1): ax.add_patch(Ellipse((x+dx*flip*s,y+.23*s),.2*s,.36*s,angle=-22*flip,fc="#dfe9f5",ec="#9db3c9",lw=.8,zorder=4))
    ax.add_patch(Ellipse((x,y),.62*s,.36*s,fc="#f2c230",ec=INK,lw=1,zorder=5))
    for dx in (-.12,.05): ax.add_patch(Ellipse((x+dx*flip*s,y),.075*s,.33*s,fc=INK,ec="none",zorder=6))
    ax.add_patch(Circle((x+.33*flip*s,y+.02*s),.12*s,fc=INK,zorder=6)); ax.plot([x+.4*flip*s,x+.54*flip*s],[y+.1*s,y+.22*s],color=INK,lw=1,zorder=6)
for x0,t,c in ((0,"Ball A: answers to the bee",BLUE),(4.75,"Ball B: yoked (a replay)",O)):
    ax.add_patch(FancyBboxPatch((x0,.9),4.4,2.35,boxstyle="round,pad=0,rounding_size=.12",fc="#fafafa",ec=LINE,lw=1.2)); ax.text(x0+2.2,3.42,t,ha="center",va="bottom",weight="bold",fontsize=12,color=c); ax.plot([x0+.3,x0+4.1],[1.45,1.45],color=LINE,lw=1.2)
bee(1.05,1.72); ax.add_patch(Circle((1.98,1.83),.38,fc=BLUE,ec="none",zorder=4)); arr(ax,(2.5,1.83),(3.5,1.83),BLUE,2.2); ax.text(2.2,2.8,"the bee pushes, and the ball rolls",ha="center",fontsize=10.5); ax.text(2.2,1.17,"ball moves only when this bee moves it",ha="center",va="center",fontsize=10,color=SEC)
bee(5.8,1.72); ax.add_patch(Circle((7.4,1.83),.38,fc=O,ec="none",zorder=4)); arr(ax,(7.92,1.83),(8.75,1.83),O,2.2,ls="-"); ax.text(6.95,2.8,"the ball rolls by itself, whatever the bee does",ha="center",fontsize=10.5)
ax.add_patch(FancyBboxPatch((7.12,1.08),.56,.2,boxstyle="round,pad=0,rounding_size=.03",fc=INK,ec="none",zorder=5)); ax.text(6.98,1.17,"hidden magnet replays\nanother bee’s ball",ha="right",va="center",fontsize=9.5,color=SEC,linespacing=1.1)
ax.text(2.2,.55,"If control is the reward, bees choose A",ha="center",va="center",fontsize=11,weight="semibold",color=BLUE); ax.text(6.95,.55,"No preference, or a preference for B, refutes it",ha="center",va="center",fontsize=11,weight="semibold",color=O)
ax.set_xlim(-.1,9.25); ax.set_ylim(.25,3.9); ax.set_aspect("equal"); ax.axis("off"); save(f,"fig7-bee-test.png")
