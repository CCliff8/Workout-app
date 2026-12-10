"""Draws every exercise illustration into img/. Run: python3 tools/figures.py"""
import math, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","img")
TH,SH,TO,UA,FA=82,80,104,58,54
FLOOR=392
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def lerp(a,b,t): return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def ik(a,c,l1,l2,s):
    """middle joint between a and c; s=+1/-1 picks the bend side"""
    dx,dy=c[0]-a[0],c[1]-a[1]; d=max(1e-6,min(math.hypot(dx,dy),l1+l2-0.01))
    x=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-x*x))*s
    ux,uy=dx/math.hypot(dx,dy),dy/math.hypot(dx,dy)
    return (a[0]+ux*x-uy*h, a[1]+uy*x+ux*h)

class Fig:
    def __init__(s): s.d=[]; s.g=[]
    def limb(s,a,b,r1,r2,tone):
        ang=math.atan2(b[1]-a[1],b[0]-a[0]); L=math.hypot(b[0]-a[0],b[1]-a[1])
        nx,ny=-math.sin(ang),math.cos(ang)
        if ny>0: nx,ny=-nx,-ny            # lit side faces up
        k=math.acos(max(-1,min(1,(r1-r2)/max(L,1e-6))))
        p=lambda c,r,t:(c[0]+r*math.cos(ang+t),c[1]+r*math.sin(ang+t))
        A,B,C,D=p(a,r1,k),p(b,r2,k),p(b,r2,-k),p(a,r1,-k)
        i=f"g{len(s.g)}"; R=max(r1,r2); m=lerp(a,b,.5)
        hi,mid,lo={"near":("#ffffff","#dfe3ea","#858c9b"),"far":("#a9b0bd","#7f8695","#464c5a"),
                   "hot":("#ffd09a","#f79436","#a34f10"),"hotfar":("#c98a50","#9c5a22","#55300f")}[tone]
        s.g.append(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="{m[0]+nx*R:.1f}" y1="{m[1]+ny*R:.1f}" x2="{m[0]-nx*R:.1f}" y2="{m[1]-ny*R:.1f}"><stop offset="0" stop-color="{hi}"/><stop offset=".45" stop-color="{mid}"/><stop offset="1" stop-color="{lo}"/></linearGradient>')
        f=lambda P:f"{P[0]:.1f},{P[1]:.1f}"
        big=1 if k>math.pi/2 else 0
        s.d.append(f'<path d="M{f(A)}L{f(B)}A{r2},{r2} 0 {1 if 2*k>math.pi else 0} 0 {f(C)}L{f(D)}A{r1},{r1} 0 {1 if 2*k<math.pi else 0} 0 {f(A)}Z" fill="url(#{i})" stroke="#0b0f1a" stroke-width="1.6"/>')
    def ball(s,c,r,tone="near"):
        i=f"g{len(s.g)}"
        hi,lo={"near":("#ffffff","#868d9c"),"far":("#a9b0bd","#464c5a")}[tone]
        s.g.append(f'<radialGradient id="{i}" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="{hi}"/><stop offset=".55" stop-color="{"#dfe3ea" if tone=="near" else "#7f8695"}"/><stop offset="1" stop-color="{lo}"/></radialGradient>')
        s.d.append(f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="url(#{i})" stroke="#0b0f1a" stroke-width="1.6"/>')
    def leg(s,hip,knee,ankle,toe,tone,hot=False):
        t=("hot" if tone=="near" else "hotfar") if hot else tone
        s.limb(hip,knee,22,14,t); s.limb(knee,ankle,15,9,tone); s.limb(ankle,toe,10,7,tone)
    def arm(s,sh,el,ha,tone,hot=False):
        t=("hot" if tone=="near" else "hotfar") if hot else tone
        s.ball(sh,15,tone); s.limb(sh,el,14,10,t); s.limb(el,ha,11,7,tone); s.ball(ha,8,tone)
    def torso(s,hip,sh,hot=False):
        mid=lerp(hip,sh,.68 if "core" in hot else .45)
        s.limb(hip,mid,23,19,"near"); s.limb(mid,sh,19,27,"hot" if hot else "near")
    def head(s,sh,c):
        s.limb(sh,lerp(sh,c,.7),10,9,"near"); s.ball(c,24)
    def svg(s,extra_back="",extra_front="",sx=340,sw=190):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 453" width="680" height="453"><defs>'
          '<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfd4ff" stop-opacity=".02"/><stop offset="1" stop-color="#bfd4ff" stop-opacity=".13"/></linearGradient>'
          '<radialGradient id="pool"><stop offset="0" stop-color="#7f93bd" stop-opacity=".55"/><stop offset="1" stop-color="#7f93bd" stop-opacity="0"/></radialGradient>'
          +"".join(s.g)+'</defs><rect width="680" height="453" fill="#0e1321"/>'
          f'<path d="M{sx-50},0H{sx+50}L{sx+sw+40},{FLOOR+8}H{sx-sw-40}Z" fill="url(#beam)"/>'
          f'<ellipse cx="{sx}" cy="{FLOOR+8}" rx="{sw+60}" ry="34" fill="url(#pool)"/>'
          +extra_back+f'<ellipse cx="{sx}" cy="{FLOOR+6}" rx="{sw}" ry="9" fill="#000" opacity=".38"/>'
          +"".join(s.d)+extra_front+'</svg>')

# ---------- Posing ----------
# Points are (x, y) on a 680x453 canvas. Thumbnails show only x 113..566.
def unit(a,b):
    d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1
    return ((b[0]-a[0])/d,(b[1]-a[1])/d)
def toward(a,b,l):
    u=unit(a,b); return (a[0]+u[0]*l,a[1]+u[1]*l)

def arm(h,e=None,s=1,off=None): return dict(h=h,e=e,s=s,off=off)
def leg(a,k=None,s=-1,toe=(36,8),off=None): return dict(a=a,k=k,s=s,toe=toe,off=off)

def side(sh,hip,arms,legs,hot=(),head=None,off=(20,-8),back="",front="",sw=170):
    """Side view. arms/legs are [far, near]. hot: leg, arm, chest, core."""
    f=Fig()
    u=unit(hip,sh)
    hd=head or (sh[0]+u[0]*38,sh[1]+u[1]*38)
    def draw_arm(i):
        d=arms[i]; o=(0,0) if i else (d["off"] if d["off"] is not None else off)
        S=add(sh,o); H=add(d["h"],o) if not i else d["h"]
        E=add(d["e"],o) if d["e"] else ik(S,H,UA,FA,d["s"])
        f.arm(S,E,H,"near" if i else "far","arm" in hot)
    def draw_leg(i):
        d=legs[i]; o=(0,0) if i else (d["off"] if d["off"] is not None else off)
        h=add(hip,o); a=add(d["a"],o)
        k=add(d["k"],o) if d["k"] else ik(h,a,TH,SH,d["s"])
        f.leg(h,k,a,add(a,d["toe"]),"near" if i else "far","leg" in hot)
    draw_arm(0); draw_leg(0)
    mid=lerp(hip,sh,.45)
    f.limb(hip,mid,23,19,"hot" if "core" in hot else "near")
    f.limb(mid,sh,19,27,"hot" if "chest" in hot else "near")
    f.head(sh,hd); draw_leg(1); draw_arm(1)
    return f.svg(extra_back=back,extra_front=front,sw=sw)

def box(x,y,w,color="#3d5f86",top="#8fd0ff"):
    """a bench / step / table drawn from its top edge down to the floor"""
    return (f'<g stroke="#0b0f1a" stroke-width="1.6"><rect x="{x+6}" y="{y+10}" width="12" height="{FLOOR-y-10}" rx="4" fill="{color}"/>'
            f'<rect x="{x+w-18}" y="{y+10}" width="12" height="{FLOOR-y-10}" rx="4" fill="{color}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="7" fill="{top}"/></g>')
def block(x,y,w): return f'<rect x="{x}" y="{y}" width="{w}" height="{FLOOR+6-y}" rx="9" fill="#3d5f86" stroke="#8fd0ff" stroke-width="4"/>'
def towel(*pts): return '<path d="M'+"L".join(f"{x},{y}" for x,y in pts)+'" fill="none" stroke="#8fd0ff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'

# ---------- Push-ups ----------
def pushbody(shoulder,ankle):
    sh=toward(ankle,shoulder,268); return sh,toward(ankle,shoulder,TH+SH+1)
def pushlike(shoulder,ankle,hand,hot=("arm","chest"),back="",elbow=None):
    sh,hip=pushbody(shoulder,ankle)
    lg=leg(ankle,k=lerp(hip,ankle,TH/(TH+SH)),toe=(-8,22))
    return side(sh,hip,[arm(hand,e=elbow),arm(hand,e=elbow)],[lg,lg],hot,head=(sh[0]+36,sh[1]-8),off=(20,-10),back=back,sw=190)

def pushups(n): return pushlike([(428,278),(446,346)][n],(168,368),(440,388))
def decline(n): return pushlike([(437,282),(436,350)][n],(172,300),(442,388),back=box(128,312,88))
def incline(n): return pushlike([(371,195),(414,262)][n],(170,370),(394,298),back=box(372,308,96),elbow=[None,(362,262)][n])
def plyo(n): return pushlike([(410,250),(446,346)][n],(168,368),[(458,336),(440,388)][n])

def pike(n):
    sh,hip=[((370,314),(295,242)),((392,334),(312,262))][n]
    lg=leg((212,374),toe=(24,14))
    return side(sh,hip,[arm((444,388)),arm((444,388))],[lg,lg],("arm","chest"))

def front_push(sl,sr,hl,hr,el=None,er=None):
    """head-on view, used where the hand placement is the point"""
    f=Fig(); c=lerp(sl,sr,.5)
    for x in (-34,34):
        hip=(c[0]+x*.6,c[1]-6); a=(340+x*1.5,372)
        f.limb(hip,a,17,10,"far"); f.ball(a,11,"far")
    for S,H,E in ((sl,hl,el),(sr,hr,er)):
        side_=1 if S[0]<c[0] else -1
        f.arm(S,E or ik(S,H,UA+4,FA+4,side_),H,"near",True)
    f.limb(sl,sr,27,27,"hot")
    f.ball((c[0],c[1]-18),30)
    return f.svg(sw=190)
def wide(n):
    return [front_push((300,296),(380,296),(212,386),(468,386),(246,336),(434,336)),
            front_push((300,344),(380,344),(212,386),(468,386),(218,330),(462,330))][n]
def archer(n):
    return [front_push((300,296),(380,296),(214,386),(466,386),(248,336),(432,336)),
            front_push((236,338),(316,338),(214,386),(466,386),(180,350),(392,362))][n]

def dips(n):
    sh,hip=[((292,170),(310,272)),((292,232),(310,334))][n]
    a=arm((268,284),e=[None,(240,250)][n],s=-1); lg=leg((430,378))
    return side(sh,hip,[a,a],[lg,lg],("arm",),head=(sh[0]+6,sh[1]-40),back=box(184,292,100))

# ---------- Legs ----------
def squatpose(sh,hip,hand,ankle=(340,378),elbow=1):
    a=arm(hand,s=elbow); lg=leg(ankle)
    u=unit(hip,sh)
    return side(sh,hip,[a,a],[lg,lg],("leg",),head=(sh[0]+u[0]*34+4,sh[1]+u[1]*40),off=(26,-7),sw=130)
def squat(n):
    return squatpose(*[((338,116),(332,218),(352,222)),((338,226),(272,306),(448,224))][n])
def jumpsquat(n):
    if n==0: return squatpose((352,232),(276,308),(270,300),elbow=-1)
    a=arm((296,150),s=-1); lg=leg((332,334),toe=(18,28))
    return side((338,76),(332,178),[a,a],[lg,lg],("leg",),head=(348,38),off=(26,-7),sw=130)

def lungepose(sh,hip,near_foot,far_foot,hands,near_toe=(36,8),far_toe=(24,20)):
    far=leg(far_foot,toe=far_toe,off=(8,-6)); near=leg(near_foot,toe=near_toe,off=(0,0))
    return side(sh,hip,[arm(hands[0]),arm(hands[1])],[far,near],("leg",),head=(sh[0]+6,sh[1]-40),off=(18,-8))
def split(n):
    sh,hip=[((328,146),(325,250)),((328,200),(325,304))][n]
    h=(342,hip[1]-12)
    return lungepose(sh,hip,(420,378),(236,368),(h,h))
def lunge(n):
    if n==0: return lungepose((336,116),(332,218),(344,378),(322,378),((318,220),(354,218)),far_toe=(36,8))
    return lungepose((330,196),(326,300),(428,378),(228,368),((392,262),(280,276)))
def reverse(n):
    if n==0: return lungepose((336,116),(332,218),(344,378),(322,378),((370,168),(374,172)),far_toe=(36,8))
    return lungepose((350,196),(338,300),(396,378),(228,368),((396,238),(400,242)))

def stepup(n):
    step=block(352,342,104)
    if n==0:
        return side((336,118),(320,220),[arm((364,214)),arm((300,216))],
            [leg((300,378),off=(0,0)),leg((388,330),off=(0,0))],("leg",),head=(342,80),off=(18,-8),back=step)
    return side((388,68),(382,170),[arm((346,150),s=-1),arm((432,120))],
        [leg((434,246),k=(458,166),toe=(26,20),off=(0,0)),leg((386,328),off=(0,0))],("leg",),head=(394,34),off=(16,-6),back=step,sw=140)

def pistol(n):
    sh,hip=[((330,116),(320,218)),((318,204),(272,302))][n]
    hand=[(436,140),(424,214)][n]
    free=leg([(446,300),(430,306)][n],s=1 if n else -1,toe=(26,-22),off=(8,-6))
    return side(sh,hip,[arm(hand),arm(hand)],[free,leg((338,378),off=(0,0))],("leg",),
        head=(sh[0]+10,sh[1]-38),off=(18,-8),back=box(196,316,100))

def skater(n):
    f=Fig(); m=lambda p:(680-p[0],p[1]) if n else p
    def L(a,b,r1,r2,t): f.limb(m(a),m(b),r1,r2,t)
    def B(c,r,t="near"): f.ball(m(c),r,t)
    hip=(292,262); sh=(276,166)
    L((312,264),(362,324),20,13,"hotfar"); L((362,324),(420,300),14,9,"far"); B((424,298),10,"far")
    B((306,170),15,"far"); L((306,170),(352,208),13,9,"far"); L((352,208),(398,186),10,7,"far"); B((398,186),8,"far")
    L(hip,sh,24,30,"near"); L(sh,(272,142),10,9,"near"); B((268,120),24)
    L((276,264),(232,314),22,14,"hot"); L((232,314),(262,378),15,9,"near"); L((262,378),(232,386),10,7,"near")
    B((250,172),15); L((250,172),(262,228),14,10,"near"); L((262,228),(312,252),11,7,"near"); B((312,252),8)
    return f.svg(sw=190)

# ---------- Pull ----------
def row(n):
    ank=(500,378); hand=(288,184)
    th=math.radians([20.5,34][n]); R=262
    sh=(ank[0]-R*math.cos(th), ank[1]-R*math.sin(th))
    hip=toward(ank,sh,TH+SH)
    lg=leg(ank,k=lerp(hip,ank,TH/(TH+SH)),toe=(12,-30)); u=unit(ank,sh)
    table=box(168,162,156)
    return side(sh,hip,[arm(hand,off=None),arm(hand)],[lg,lg],("arm","chest"),
        head=(sh[0]+u[0]*42,sh[1]+u[1]*42-6),off=(14,-4),back=table,sw=190)

def towelrow(n):
    sh,hip=[((372,144),(326,238)),((300,120),(292,224))][n]
    hand=[(266,172),(286,176)][n]; elbow=[None,(352,170)][n]
    lg=leg((250,378),toe=(-36,8))
    door=('<rect x="150" y="56" width="26" height="336" rx="6" fill="#3d5f86" stroke="#0b0f1a" stroke-width="1.6"/>'
          +towel((176,160),hand))
    return side(sh,hip,[arm((sh[0]+16,sh[1]+108)),arm(hand,e=elbow)],[lg,lg],("arm","chest"),
        head=(sh[0]-4,sh[1]-40),off=(18,-8),back=door)

def curl(n):
    hand=[(392,192),(386,172)][n]
    a=arm(hand,e=(338,174)); lg=leg((332,378))
    return side((334,116),(332,218),[a,a],[lg,lg],("arm",),head=(340,76),off=(22,-8),
        front=towel(hand,(352,386),(386,386)),sw=130)

def superman(n):
    sh,hip,ankle,hand=[((406,368),(302,372),(150,380),(512,382)),
                       ((402,340),(304,372),(158,326),(504,296))][n]
    u=unit(hip,sh); a=arm(hand,e=lerp(sh,hand,.52)); lg=leg(ankle,k=lerp(hip,ankle,TH/(TH+SH)),toe=(-26,2))
    return side(sh,hip,[a,a],[lg,lg],("core","leg"),head=(sh[0]+u[0]*36,sh[1]+u[1]*36-8),off=(14,-12),sw=190)

# ---------- Floor work (lying on the back, head on the left) ----------
def supine(sh,hip,arms,legs,hot,off=(14,-12),head=None):
    return side(sh,hip,arms,legs,hot,head=head or (sh[0]-40,sh[1]-4),off=off,sw=190)
def bridge(n):
    hip=[(339,374),(323,312)][n]; a=arm((338,386)); lg=leg((434,378),s=-1,toe=(34,6))
    return supine((236,370),hip,[a,a],[lg,lg],("core","leg"))
def sbridge(n):
    hip=[(339,374),(323,312)][n]; a=arm((338,386))
    out=[(486,318),(466,236)][n]
    free=leg(out,k=lerp(hip,out,.5),toe=(18,-22)); down=leg((434,378),toe=(34,6),off=(0,0))
    return supine((236,370),hip,[a,a],[free,down],("core","leg"))
def hollow(n):
    sh,hip,ankle,hand=[((220,372),(324,376),(484,378),(118,378)),
                       ((228,338),(322,374),(478,322),(128,306))][n]
    a=arm(hand,e=lerp(sh,hand,.52)); lg=leg(ankle,k=lerp(hip,ankle,.5),toe=(26,-8))
    return supine(sh,hip,[a,a],[lg,lg],("core",),head=(sh[0]-36,sh[1]-[6,22][n]))
def deadbug(n):
    sh,hip=(236,368),(340,374)
    up=arm((240,258),e=(240,312)); bent=leg((428,292),k=(350,292),toe=(14,-28))
    over=arm((130,376),e=(182,382)); straight=leg((496,344),k=(420,360),toe=(18,-24))
    arms=[over,up] if n else [up,up]; legs=[bent,straight] if n else [bent,bent]
    return supine(sh,hip,arms,legs,("core",),off=(18,-10))
def legraise(n):
    hip=(332,372); a=arm((330,386)); end=[(492,366),(356,214)][n]
    lg=leg(end,k=lerp(hip,end,.5),toe=[(14,-28),(-28,-10)][n])
    return supine((228,370),hip,[a,a],[lg,lg],("core",))

# ---------- Core ----------
def plank(n):
    ankle=(170,368); sh=(420,[318,314][n]); hip=toward(ankle,sh,TH+SH)
    a=arm((486,386),e=(424,386)); lg=leg(ankle,k=lerp(hip,ankle,TH/(TH+SH)),toe=(-8,22))
    return side(sh,hip,[a,a],[lg,lg],("core",),head=(sh[0]+38,sh[1]-6),off=(18,-10),sw=190)
def sideplank(n):
    ankle=(178,374); sh=(420,296); hip=[(300,368),(299,333)][n]
    down=arm((484,386),e=(428,386),off=(0,0)); up=arm((418,184),e=(420,240))
    lg=leg(ankle,k=lerp(hip,ankle,TH/(TH+SH)),toe=(-10,16))
    return side(sh,hip,[down,up],[lg,lg],("core",),head=(sh[0]+36,sh[1]-18),off=(8,-6),sw=190)
def climbers(n):
    sh,hip=pushbody((428,278),(168,368))
    h=arm((440,388))
    straight=lambda o: leg((168,368),k=lerp(hip,(168,368),TH/(TH+SH)),toe=(-8,22),off=o)
    tucked=lambda o: leg((300,366),k=(370,338),toe=(-6,22),off=o)
    legs=[straight((20,-10)),tucked((0,0))] if n==0 else [tucked((20,-10)),straight((0,0))]
    return side(sh,hip,[h,h],legs,("core",),head=(sh[0]+36,sh[1]-8),off=(20,-10),sw=190)
def birddog(n):
    sh,hip=(396,294),(294,298)
    floor_arm=arm((412,388)); knee=leg((212,378),k=(288,378),toe=(-30,4))
    if n==0: arms,legs=[floor_arm,floor_arm],[knee,knee]
    else:
        reach=arm((506,270),e=(452,282)); back=leg((136,286),k=(214,292),toe=(-26,4),off=(0,0))
        arms,legs=[reach,floor_arm],[knee,back]
    return side(sh,hip,arms,legs,("core",),head=(sh[0]+38,sh[1]-12),off=(22,-10),sw=190)

# file name (the app's image id, do not rename) -> pose
ALL={"Pushups":pushups,"Push-Up_Wide":wide,"Incline_Push-Up":incline,"Decline_Push-Up":decline,
 "fig-pike-pushup":pike,"fig-archer-pushup":archer,"Plyo_Push-up":plyo,"Bench_Dips":dips,
 "Bodyweight_Squat":squat,"Freehand_Jump_Squat":jumpsquat,"Split_Squats":split,
 "Bodyweight_Walking_Lunge":lunge,"Crossover_Reverse_Lunge":reverse,"Step-up_with_Knee_Raise":stepup,
 "fig-pistol-squat":pistol,"Lateral_Bound":skater,"Inverted_Row":row,"fig-towel-row":towelrow,
 "fig-towel-curl":curl,"Superman":superman,"Butt_Lift_Bridge":bridge,"Single_Leg_Glute_Bridge":sbridge,
 "Plank":plank,"Side_Bridge":sideplank,"fig-hollow-hold":hollow,"Mountain_Climbers":climbers,
 "Dead_Bug":deadbug,"Flat_Bench_Lying_Leg_Raise":legraise,"fig-bird-dog":birddog}

if __name__=="__main__":
    for name,fn in ALL.items():
        for n in (0,1):
            with open(f"{OUT}/{name}-{n}.svg","w") as fh: fh.write(fn(n))
    print(len(ALL),"exercises drawn")
