# Visual approximation from BV1bh4y1S7QT at 00:37 and 01:25.
# Horizontal coordinates are in plan pixels, vertical coordinates in metres.
from math import sin,cos,pi,radians
from random import Random
from mathutils import Vector
from collections import defaultdict
S=210/137
def build(items):
    parts=defaultdict(lambda:([],[]))
    rng=Random(37)
    def frame(x,y,angle=-24):
        a=radians(angle)
        def point(u,v,z):
            return Vector(((x-1250+u*cos(a)-v*sin(a))*S,(730-y-u*sin(a)-v*cos(a))*S,z))
        return point
    axis=frame(1212,744)
    def mesh(n,c,points,faces):
        vv,ff=parts[n,c]; k=len(vv)
        vv.extend(points)
        ff.extend(tuple(k+i for i in f) for f in faces)
    def rings(n,c,lo,hi):
        m=len(lo)
        faces=[tuple(reversed(range(m))),tuple(range(m,m*2))]
        faces.extend((i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m))
        mesh(n,c,lo+hi,faces)
    def box(n,c,u,v,w,d,z,h,f=axis):
        def rect(zz):
            return [f(u+i*w/2,v+j*d/2,zz) for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
        rings(n,c,rect(z),rect(z+h))
    def beam(n,c,p,q,r,t=None,m=6):
        a=(q-p).normalized(); b=a.orthogonal().normalized(); d=a.cross(b)
        circle=[b*cos(i*2*pi/m)+d*sin(i*2*pi/m) for i in range(m)]
        rings(n,c,[p+r*i for i in circle],[q+(t if t else r)*i for i in circle])
    def tree(u,v,h,f=axis):
        p=f(u,v,.12); top=p+Vector((0,0,h))
        beam('Trunks','715446',p,top,.18,.11)
        green=rng.choice(['54845a','417456','699258','38715b'])
        for i in range(3):
            a=i*2.094
            mid=p.lerp(top,.63+.08*i)+Vector((cos(a)*h*.15,sin(a)*h*.15,0))
            beam('Canopy',green,mid-Vector((0,0,.22*h)),mid,.12*h,.255*h,7)
            beam('Canopy',green,mid,mid+Vector((0,0,.25*h)),.255*h,.078*h,7)
    for x,y in [(1191,764),(1234,728)]:
        f=frame(x,y,-25)
        box('Deck','b9b6ab',0,0,7,76,.145,.12,f)
        # Ramp aprons meet the skewed edge of the waterfront square.
        box('Apron','c2bcb1',0,38,7,14,.145,.112,f)
        for s in [-1,1]:
            for z in [.53,1.18]:
                box('Balustrade','f4efe3',s*3.37,0,.16,76,z,.14,f)
            for j in range(-19,20):
                box('Posts','e6ded0',s*3.37,j*2,.23,.23,.265,1.12,f)
            for j in range(-3,4):
                box('Lights','454e52',s*3.26,j*11,.09,.09,1.25,1.85,f)
                box('Lantern','fff2bf',s*3.26,j*11,.26,.26,3.1,.41,f)
            for j in range(-2,3):
                box('Planters','798790',s*2.48,j*13,1.1,1.5,.265,.68,f)
                box('Hedge','416c42',s*2.48,j*13,1,1.42,.945,.68,f)
    box('NorthPlaza','c3c3bc',0,-41,68,24,.125,.08)
    for j in range(-6,7):
        box('NorthGrid','888f90',j*5,-41,.17,24,.206,.02)
    for j in range(5):
        box('NorthGrid','888f90',0,-31-j*5,68,.17,.227,.01)
    for u in range(-18,19,6):tree(u,-32,rng.uniform(5,8))
    for sign in [-1,1]:
        for j in range(6):
            tree(sign*(38+5*j),-37,rng.uniform(6,9))
            tree(sign*(34+5*j),63,rng.uniform(7,11))
    box('Square','d6cfc1',0,53,70,30,.12,.085)
    for i in range(-6,7):box('Inlay','a99d91',5*i,53,.22,30,.205,.015)
    for i in range(6):box('Inlay','b1a698',0,40+5*i,70,.2,.222,.015)
    box('Crossing','707779',0,72,83,8,.1,.145)
    for s in [-1,1]:
        for j in range(9):box('Zebra','fff9ed',s*27,69+j*.75,4,.35,.245,.015)
        for v in [44,58]:
            box('Hedge','5f8643',s*16,v,3,8,.21,.58)
        box('Promenade','d7d0c5',s*24,140,9,128,.1,.092)
        for i in range(12):
            tree(s*20,80+10*i,rng.uniform(4.2,7.5))
            box('Paving','aaa498',s*24,82+10*i,9,.6,.195,.025)
        for i in range(6):tree(s*15,148+10*i,rng.uniform(7,11))
    box('LawnBase','a19a90',0,140,39,128,.11,.06)
    for i in range(4):box('Lawn','8bac60',0,82+15*i,36,11,.17,.065)
    box('Lawn','83a861',0,170,36,67,.17,.065)
    box('SculptureGarden','4f7543',0,171,6,35,.235,.68)
    box('SculptureGarden','c3c8bc',0,171,5,34,.915,.06)
    for i,c in enumerate(['b45278','dc8055','d6b642','7497a3','8974a0','af617f']):
        beam('ArtMarkers',c,axis(-.85,157+i*5,1),axis(.85,159+i*5,3.8),.55,.28)
    box('Garden','5c853d',0,51,13,7,.21,.45)
    box('Plinth','343d42',0,51,6,3,.66,1.6)
    for i in range(43):
        a=i*2.4; r=rng.uniform(1.7,4.8)
        p=axis(0,51,2.26); q=axis(.28*cos(a),51+.28*sin(a),5.4)
        end=axis(r*cos(a),51+r*sin(a),14-r*1.1+rng.random()*2)
        beam('RedTree','a82f38',p,q,.14,.09)
        beam('RedTree','d3433f',q,end,.102,.055)
    # White gateway seen beyond lawns. Conceptual span and thickness.
    for j in range(32):
        def arc(k,r,v):
            a=k*pi/32
            return axis(r*cos(a),215+v,.25+r*S*sin(a))
        rings('Gateway','fffdf6',[arc(k,r,-1.4) for k,r in [(j,15),(j+1,15),(j+1,18),(j,18)]],
              [arc(k,r,1.4) for k,r in [(j,15),(j+1,15),(j+1,18),(j,18)]])
    # Repeated facade types based on the aerial, no inferred room interiors.
    for it in items:
        n=it['name']; h=it['height']
        if not n.startswith(('North','T5','T6','T7','South','Lakefront')):continue
        p=[Vector(a) for a in it['outline']]
        center=sum(p,Vector((0,0)))/4
        w=(p[1]-p[0]).length/S; d=(p[2]-p[1]).length/S
        dorm=n.startswith(('North','T'))
        f=frame(1250+center.x/S,730-center.y/S,0 if dorm else -24)
        it['color']='e7d8bd' if not n.startswith(('T6','T7')) else 'e6b378'
        floors=round(h/(3.72 if dorm else 4.15))
        step=h/floors
        box(n+'Base','81594d',0,0,w+.16,d+.16,.02,step-.05,f)
        if d>w and not dorm:continue
        roof='8d4840' if dorm else '405366'
        box(n+'Eave','ede4d5',0,0,w+.8,d+.8,h,.42,f)
        def rr(wd,dp,z):
            return [f(i*wd/2,j*dp/2,z) for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
        rings(n+'Roof',roof,rr(w+.75,d+.75,h+.42),rr(w-2.3,d*.36,h+2.4))
        bays=max(3,round(w/2.65))
        for s in [-1,1]:
            for k in range(floors):
                z=k*step
                box(n+'Glass','3a505e',0,s*(d/2+.102),w-1.2,.065,z+.8,step*.6,f)
                if dorm:
                    box(n+'Slab','b1927c',0,s*(d/2+.3),w-1.1,.61,z+.28,.21,f)
                    box(n+'Rail','e3dad0',0,s*(d/2+.57),w-1.1,.08,z+1.18,.1,f)
            for k in range(bays+1):
                box(n+'Pier',it['color'],(w-1.05)*(k/bays-.5),s*(d/2+.25),.39,.56,.2,h-.2,f)
    return parts
