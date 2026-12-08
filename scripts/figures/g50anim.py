import os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _paths import OUTDIR, ROBOT_SRC, REPO
from common import *
# ---------- 5-0 overview: one obstacle, two planners (two-button animation) ----------
# Same grid as g50.py. Manhattan button: the robot plans its one route, drives
# east and bumps into the obstacle, backs up and tries again (a few times).
# BFS button: it plans the route around, drives to (1, 0), pauses, then goes
# around the obstacle to D. Brad, 2026-12-08.
RED,GRN,NAVY="#D1182C","#2E7D32","#142D50"
BOX=(2,0)
manh=[(0,0),(1,0),(2,0),(3,0),(3,1),(3,2)]
bfs=[(0,0),(1,0),(1,1),(2,1),(3,1),(3,2)]
g=G(80,112,sp=80)
S=0.42; FRONT=80*S; SPEED=90.0; TURN=0.7
P=g.p
frames=[]          # (t, x, y, heading); heading 0 = north, 90 = east
def add(t,x,y,h): frames.append((round(t,3),x,y,h))

sx,sy=P(0,0)
add(0.0,sx,sy,0)
seg={}; trails=[]; bonks=[]
GAP=0.6; t=0.4

def drive(t,x,y,h,tx,ty,trail):
    d=math.hypot(tx-x,ty-y); t+=d/SPEED; add(t,tx,ty,h); trail.append((t,tx,ty)); return t,tx,ty
def turn(t,x,y,h,nh):
    t+=TURN; add(t,x,y,nh); return t,nh

# --- Manhattan: one route, straight into the box, bump bump bump
s0=t; add(t-0.001,sx,sy,0); x,y,h=sx,sy,0; tr=[(t,x,y)]
t+=0.5; add(t,x,y,h)                     # plan shown, robot sits
t,h=turn(t,x,y,h,90)
bx,_=P(*BOX); hit=bx-16-FRONT+2           # front edge touches the box
t,x,y=drive(t,x,y,h,hit,y,tr); bonks.append(t)
for back in (16,13,16):
    t+=0.30; add(t,x-back,y,h)
    t+=0.18; add(t,x,y,h); bonks.append(t)
t+=0.25; add(t,x,y,h)
t+=1.8; add(t,x,y,h)
seg['manhattan']=(round(s0,3),round(t,3)); trails.append((s0,t,tr,RED)); mend=t
t+=GAP

# --- BFS: around the box, with a short pause at (1, 0)
s0=t; add(t-0.001,sx,sy,0); x,y,h=sx,sy,0; tr=[(t,x,y)]
t+=0.5; add(t,x,y,h)
t,h=turn(t,x,y,h,90)
tx,ty=P(1,0); t,x,y=drive(t,x,y,h,tx,ty,tr)
t+=1.0; add(t,x,y,h); tr.append((t,x,y))  # the pause
t,h=turn(t,x,y,h,0);  tx,ty=P(1,1); t,x,y=drive(t,x,y,h,tx,ty,tr)
t,h=turn(t,x,y,h,90); tx,ty=P(3,1); t,x,y=drive(t,x,y,h,tx,ty,tr)
t,h=turn(t,x,y,h,0);  tx,ty=P(3,2); t,x,y=drive(t,x,y,h,tx,ty,tr)
t+=2.0; add(t,x,y,h)
seg['bfs']=(round(s0,3),round(t,3)); trails.append((s0,t,tr,GRN))
T=round(t+0.4,2); add(T,x,y,h)   # dur prints T to 2 places, so T must be exactly that
frames.sort(key=lambda f:f[0])

DUR=f'dur="{T:.2f}s" repeatCount="indefinite"'
def kt(v): return f"{min(max(v/T,0.0),1.0):.5f}"
def vis(a,b): return f'<animate attributeName="opacity" values="0;1;0" keyTimes="0;{max(a/T,0.0001):.5f};{min(b/T,0.9999):.5f}" calcMode="discrete" {DUR}/>'
def first(b): return f'<animate attributeName="opacity" values="1;0" keyTimes="0;{b/T:.5f}" calcMode="discrete" {DUR}/>'

b=['<text class="h" x="20" y="26">One obstacle, two planners</text>']
b+=g.base(axes=True,north=False)
anim=[]
# planned routes, dashed, shown for their whole mode (planned before the robot moves)
def dashed(pts,col): return 'M '+' L '.join(f'{a} {c}' for a,c in (P(*q) for q in pts))
s0,s1=seg['manhattan']
anim.append(f'<g opacity="0">{vis(s0,s1)}<path d="{dashed(manh,RED)}" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="7 6" stroke-linejoin="round" opacity="0.7"/></g>')
s0,s1=seg['bfs']
anim.append(f'<g opacity="0">{vis(s0,s1)}<path d="{dashed(bfs,GRN)}" fill="none" stroke="{GRN}" stroke-width="3" stroke-dasharray="7 6" stroke-linejoin="round" opacity="0.7"/></g>')
# trails drawn behind the robot as it drives
for (a,c,tr,col) in trails:
    pts=[(px,py) for (_,px,py) in tr]
    L=sum(math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]) for i in range(1,len(pts)))
    # reveal: walk the trail points in time order
    acc=0.0; ks=[0.0,max(a/T,0.0001)]; vs=[L,L]
    for i in range(1,len(tr)):
        acc+=math.hypot(tr[i][1]-tr[i-1][1],tr[i][2]-tr[i-1][2]); ks.append(tr[i][0]/T); vs.append(L-acc)
    ks.append(1.0); vs.append(vs[-1])
    d=' '.join(f'{px:.1f},{py:.1f}' for px,py in pts)
    anim.append(f'<g opacity="0">{vis(a,c)}<polyline points="{d}" fill="none" stroke="{col}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" opacity="0.75" stroke-dasharray="{L:.0f} {L+20:.0f}">'
                f'<animate attributeName="stroke-dashoffset" values="{";".join(f"{v:.0f}" for v in vs)}" keyTimes="{";".join(f"{k:.5f}" for k in ks)}" {DUR}/></polyline></g>')
# the obstacle (static), with a little shake on every bump
ox,oy=P(*BOX)
sh_k=[0.0]; sh_v=["0 0"]
for bt in bonks:
    sh_k+=[bt/T,(bt+0.06)/T,(bt+0.12)/T]; sh_v+=["0 0","3 0","0 0"]
sh_k.append(1.0); sh_v.append("0 0")
anim.append(f'<g><animateTransform attributeName="transform" type="translate" values="{";".join(sh_v)}" keyTimes="{";".join(f"{k:.5f}" for k in sh_k)}" {DUR}/>'
            f'<rect x="{ox-16}" y="{oy-16}" width="32" height="32" rx="3" fill="#C8A26B" stroke="#7A5C2E" stroke-width="1.6"/></g>')
# "bonk!" on each bump
for i,bt in enumerate(bonks):
    dx=(-30,30,-26,32)[i%4]; dy=(-30,-34,-28,-32)[i%4]
    anim.append(f'<g opacity="0">{vis(bt,bt+0.42)}<text class="nb" x="{ox+dx}" y="{oy+dy}" text-anchor="middle" style="fill:{RED};font-size:14px">bonk!</text>'
                f'<path d="M {ox-14} {oy-20} l -6 -8 M {ox} {oy-22} l 0 -9 M {ox+14} {oy-20} l 6 -8" stroke="{RED}" stroke-width="2.2" stroke-linecap="round"/></g>')
for q,l,c in (((0,0),"S",NAVY),((3,2),"D",GRN)):
    x,y=P(*q); anim.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}" stroke="#FFFFFF" stroke-width="2"/><text class="sm" x="{x}" y="{y+4}" text-anchor="middle" style="fill:#FFFFFF;font-weight:700">{l}</text>')
# the robot
trs=";".join(f"{f[1]:.1f} {f[2]:.1f}" for f in frames); ros=";".join(f"{f[3]:.1f}" for f in frames)
keys=";".join(kt(f[0]) for f in frames[:-1])+";1"   # a linear animation is dropped unless its last keyTime is exactly 1
anim.append(f'<g><animateTransform attributeName="transform" type="translate" values="{trs}" keyTimes="{keys}" {DUR}/>'
            f'<g><animateTransform attributeName="transform" type="rotate" values="{ros}" keyTimes="{keys}" {DUR}/>'
            f'<use href="#pcXRP" transform="scale({S})"/></g></g>')
# cards on the right
X=400
def card(y,col,lines):
    o=f'<rect x="{X}" y="{y}" width="262" height="{30+20*len(lines)}" rx="10" fill="#FFFFFF" stroke="{col}" stroke-width="2"/>'
    for i,(cls,tx) in enumerate(lines):
        st=f' style="fill:{col}"' if i==0 else ''
        o+=f'<text class="{cls}" x="{X+14}" y="{y+24+i*20}"{st}>{tx}</text>'
    return o
anim.append(f'<g opacity="0">{first(seg["manhattan"][0])}<text class="n" x="{X}" y="124">Press a button to send the robot</text><text class="n" x="{X}" y="144">from S to D with each planner.</text></g>')
s0,s1=seg['manhattan']
anim.append(f'<g opacity="0">{vis(s0,s1)}'+card(92,RED,[("nb","Module 4 · Manhattan"),("n","across, then up: one route only,"),("n","and it runs into the obstacle."),("n","So it tries again. And again.")])+'</g>')
s0,s1=seg['bfs']
anim.append(f'<g opacity="0">{vis(s0,s1)}'+card(92,GRN,[("nb","Module 5 · breadth-first search"),("n","plans a shortest route around"),("n","anything blocked: 5 steps,"),("n","the same as with no obstacle.")])+'</g>')
b+=[f'<text class="sm" x="{X}" y="322">And if an obstacle turns up while it drives, the</text>',
    f'<text class="sm" x="{X}" y="338">rangefinder sees it and the robot plans again.</text>']
b.append('<g>'+''.join(anim)+'</g>')
modes=[{"label":"Manhattan","start":seg['manhattan'][0],"stop":seg['manhattan'][1]},
       {"label":"BFS","start":seg['bfs'][0],"stop":seg['bfs'][1]}]
o=svg('One obstacle, two planners',
 'An animation on a 4 by 4 grid of tape with (0, 0) at the bottom-left. An obstacle sits on the intersection (2, 0). The robot starts at S, (0, 0), and must reach D at (3, 2). Two buttons. Manhattan: its one route, dashed in red, goes across first and runs through the obstacle. The robot drives east, bumps into the obstacle, backs up a little and bumps it again, three more times. Breadth-first search: its route, dashed in green, goes around. The robot drives to (1, 0), pauses, turns up to (1, 1), drives right through (2, 1) to (3, 1) and up to D: 5 steps, the same as if the obstacle were not there. A note: if an obstacle turns up while the robot drives, the rangefinder sees it and the robot plans again.',b,H=430)
o=o.replace('<svg xmlns="http://www.w3.org/2000/svg"',"<svg xmlns=\"http://www.w3.org/2000/svg\" data-modes='"+json.dumps(modes)+"'",1)
open(OUTDIR+'obstacle-two-planners-v2.svg','w').write(o); print(seg, round(T,2), len(bonks))
