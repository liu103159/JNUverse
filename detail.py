# Visual approximation from BV1bh4y1S7QT at 00:37 and 01:25.
# Horizontal coordinates are in plan pixels, vertical coordinates in metres.
from math import sin,cos,pi,radians
from random import Random
from mathutils import Vector
from collections import defaultdict
from campus_axis import BRIDGES, NORTH, SOUTH, S, deck, world
from facades import campus_wings, library, residence
from plaza import lawn_art, plaza
def build(items):
    parts=defaultdict(lambda:([],[]))
    rng=Random(37)
    def frame(x,y,angle=-24):
        a=radians(angle)
        def point(u,v,z):
            return Vector(((x-1250+u*cos(a)-v*sin(a))*S,(730-y-u*sin(a)-v*cos(a))*S,z))
        return point
    def axis(u,v,z):
        return Vector(world(u,v,z))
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
        # Staggered crowns with uneven edges rather than stacked closed cones.
        tones = rng.choice([('426a42','658440'), ('315e46','4f8051'), ('587a3e','779347')])
        for i in range(7):
            a = i*2.4
            mid = p.lerp(top,.61+.048*i) + Vector((cos(a),sin(a),0))*h*(.22-.019*i)
            radius = h*rng.uniform(.18,.265)
            if i < 4:
                beam('Branches','715446',p.lerp(top,.38),mid,.095,.045)
            verts = [mid-Vector((0,0,radius*.78)), mid+Vector((0,0,radius))]
            for j in range(6):
                b = a+j*pi/3
                verts.append(mid+Vector((cos(b),sin(b),rng.uniform(-.3,.3)))*radius)
            faces = []
            for j in range(6):
                k, l = 2+j, 2+(j+1)%6
                faces.extend([(0,l,k),(1,k,l)])
            mesh('Canopy',tones[i//4],verts,faces)

    # A shaded forecourt in front of the two new residence wings.
    for x, y in [(1042,473),(1087,443)]:
        f = frame(x,y,0)
        box('DormWalk','c6beb0',0,10,33,3,.12,.08,f)
        for j in range(-3,4):
            tree(j*4.8, 13.8, rng.uniform(6.2,10), f)
            box('DormHedge','64813a',j*4.8,13.8,4.4,2,.16,.64,f)
    for i in range(10):
        tree(-42-i*2, -24+i*2.1, rng.uniform(7,13))
        tree(-38-i*3.6, 46, rng.uniform(7,12))
        tree(40+i*3, -41, rng.uniform(8,12))
    for s in (-1,1):
        for j in range(8):
            tree(s*(22+4*j), 226+rng.uniform(-2,2), rng.uniform(8,12))
    # Shared station coordinates keep the slab, edge beams and rails aligned.
    def span(name, color, u, width, offset, depth):
        stations = list(range(NORTH, SOUTH+1, 2))
        verts = []
        faces = [(3, 2, 1, 0)]
        for v in stations:
            z = deck(v) + offset
            k = len(verts)
            for side, rise in [(-1, 0), (1, 0), (1, depth), (-1, depth)]:
                verts.append(axis(u + side*width/2, v, z+rise))
            if k:
                for i in range(4):
                    j = (i+1) % 4
                    faces.append((k-4+i, k-4+j, k+j, k+i))
        faces.append(tuple(range(k, k+4)))
        mesh(name, color, verts, faces)

    def pier(u, v):
        # Taper the stone foot and flare into the deck on both sides of the pier.
        def foot(z, w, d):
            return [axis(u+i*w/2,v+j*d/2,z) for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
        rings('PierFoot','c69b80',foot(-.08,6.9,2.7),foot(.52,6.45,1.46))
        box('PierStem','dbc8ad',u,v,6.45,1.46,.52,deck(v)-.99)
        for side in (-1,1):
            def section(i):
                a = i*pi/20
                y = v+side*(.73+4.4*(1-cos(a)))
                top = deck(y)-.48
                base = .52+(top-.69)*sin(a)
                return [axis(u+x*side,y,h) for x,h in
                        [(-3.22,base),(3.22,base),(3.22,top),(-3.22,top)]]
            for i in range(10):
                rings('PierArch','dbc8ad',section(i),section(i+1))

    def lamp(x, v):
        z = deck(v)
        def post(h, radius, end, cap, color='283439'):
            beam('Lantern',color,axis(x,v,z+h),axis(x,v,z+end),radius,cap,8)
        post(1.28,.24,1.51,.18)
        post(1.51,.14,2.39,.09)
        post(2.39,.09,2.6,.235)
        post(2.6,.205,3.02,.345,'fff2bf')
        post(3.02,.39,3.25,.09)
        post(3.25,.084,3.4,.023)
        for i in range(6):
            a = pi*i/3
            def rim(r,h):
                return axis(x+r*cos(a)/S,v+r*sin(a)/S,z+h)
            beam('LampCage','283439',rim(.22,2.59),rim(.36,3.04),.025)

    for u in BRIDGES:
        span('Deck', 'cec7b8', u, 7, -.54, .54)
        for v in [-19, -5, 11, 25]:
            pier(u,v)
        if u < 0:
            for v in range(-25,34,8):
                box('TreeTub','a5b5ad',u,v,1.22,1.22,deck(v)-.15,.92)
                box('Topiary','55313b',u,v,1.31,1.31,deck(v)+.77,.59)
        for s in (-1, 1):
            edge = u + 3.36*s
            span('DeckBorder', 'a99d91', u+s*2.42, .14, .001, .009)
            for v in range(-29,36,4):
                # Border inlays follow the slab, leaving the walking line clear.
                box('StoneTile','bcb7aa',u+s*2.84,v,.66,.085,deck(v)-.022,.034)
            span('EdgeBeam', 'ae927a', edge, .3, -.78, .82)
            span('StonePanel', 'e8e4da', edge, .13, .08, .69)
            span('Balustrade', 'f4efe3', edge, .15, 1.12, .115)
            for v in range(NORTH, SOUTH+1, 2):
                box('Posts', 'e6ded0', edge, v, .22, .22, deck(v), 1.32)
                box('PostCap','f4efe3', edge, v, .27, .27, deck(v)+1.32,.1)
                if v < SOUTH:
                    for j in (.5,1,1.5):
                        box('Baluster','f4efe3',edge,v+j,.105,.105,deck(v+j)+.71,.47)
            for v in range(-27, 34, 10):
                lamp(edge, v)
            for v in range(-25, 34, 4):
                x = u + s*3.59
                box('Planters', '765449', x, v, .62, 3.75, deck(v)-.22, .62)
                box('Hedge', '426435', x, v, .71, 4.01, deck(v)+.4, .45)
                for j in range(-5,6):
                    y = v+j*.33
                    c = rng.choice(('b93559','d93c63','e76a83','54793b','658a49'))
                    p = axis(x+s*rng.uniform(.08,.32),y,deck(v)+.88)
                    r = rng.uniform(.22,.45)
                    beam('Bougainvillea',c,p-Vector((0,0,.22)),p,r*.64,r,6)
                    beam('Bougainvillea',c,p,p+Vector((0,0,r*.8)),r,.09,6)

    box('NorthPlaza', 'cbc8ba', 0, -47.5, 88, 33, .125, .08)
    for x in range(-40,41,4):
        for v in range(-33,-62,-4):
            if v < -44 and abs(x) >= 8:
                continue
            box('NorthGrid','888f90',x,v,.28,2.5,.206,.012)
            box('NorthGrid','888f90',x,v,2.5,.28,.219,.012)
    for u in range(-18,19,6):
        tree(u,-33,rng.uniform(5,8))
    for sign in (-1,1):
        for j in range(6):
            tree(sign*(38+5*j),-37,rng.uniform(6,9))
            tree(sign*(34+5*j),69,rng.uniform(7,11))
    # Cap the waterfront except at the two bridge entries.
    for v in (NORTH, SOUTH):
        for u, w in [(0,46),(-32.5,5),(32.5,5)]:
            box('Quay','ae927a',u,v,w,.55,-.07,.44)
            box('QuayCap','e1d4bf',u,v,w,.64,.37,.09)
            if v == SOUTH:
                for i in range(round(w/2)+1):
                    x = u+(i/round(w/2)-.5)*(w-.4)
                    box('QuayPost','e6ded0',x,v,.21,.21,.46,1.01)
                for z in (.72,1.25):
                    box('QuayRail','e8e4da',u,v,w-.2,.13,z,.14)
    library(box, tree)
    def palm(u, v):
        height = rng.uniform(7.4, 9.1)
        crown = axis(u, v, height)
        beam('PalmTrunk', '8a7052', axis(u,v,.21), crown, .29, .19, 8)
        for j in range(12):
            angle = 2.4*j
            length = 3.8-(j%3)*.63
            rise = 1.3+(j%3)*.67
            tip = Vector((cos(angle),sin(angle),0))
            lateral = Vector((-sin(angle),cos(angle),0))
            verts = [crown]
            for k in (1,2):
                mid = crown + tip*(length*k/3) + Vector((0,0,rise*k/3-.36*k*k))
                verts.extend([mid-lateral*.47, mid+Vector((0,0,.29)), mid+lateral*.47])
            verts.append(crown + tip*length + Vector((0,0,rise-3.05)))
            mesh('Fronds', ('34694b','54823d','78954d')[j%3], verts,
                 [(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,5),(5,7,6)])

    plaza(box, rings, beam, axis)
    for v in (73,206):
        box('Crossing','777d7c',0,v,94,10,.1,.145)
        for x in (-26,26):
            for j in range(11):
                box('Zebra','fff9ed',x,v-4+j*.8,5,.4,.245,.015)
        for x in range(-44,45,6):
            box('RoadStripe','f7f1cf',x,v,3,.12,.246,.012)
    for s in (-1,1):
        box('Promenade','dbd7cb',s*26,139.5,13,123,.1,.092)
        for i in range(15):
            v = 82+8*i
            box('Paving','aca89e',s*26,v,13,.52,.195,.025)
            if i < 9:
                tree(s*19, v, rng.uniform(7,10))
            else:
                palm(s*15,v)
                palm(s*21,v)
            tree(s*34, v, rng.uniform(8,12))
        for x in (20,32):
            box('PavingEdge','938b81',s*x,139.5,.19,123,.195,.02)
    box('LawnBase','c6bca9',0,139.5,39,123,.11,.06)
    for i in range(4):
        box('Lawn','88ad4b',0,85+15*i,36,11,.17,.065)
    box('Lawn','80a749',0,163.5,36,54,.17,.065)
    box('SculptureGarden','4f7543',0,164,6,35,.235,.68)
    box('SculptureGarden','c3c8bc',0,164,5,34,.915,.06)
    lawn_art(mesh, axis)
    box('GatePlaza','d6cfc1',0,215,60,28,.095,.092)
    box('GateApproach','c8c3b7',0,235,60,12,.095,.092)
    for i in range(-4,5):
        box('GatePaving','9f9789',6*i,235,.33,12,.19,.025)
    for i in range(3):
        box('GatePaving','a99d91',0,229+i*4,60,.21,.22,.01)
    for i in range(-4,5):
        box('GatePaving','aaa498',6*i,220,.33,17,.19,.025)
    for i in range(5):
        box('GatePaving','a99d91',0,212+i*4,60,.21,.22,.01)
    for s in (-1,1):
        box('GateFoot','e0dcd5',16.5*s,215,4.2,4.3,.185,.35)
        box('GateFoot','f1ebdc',16.5*s,215,3.78,3.62,.535,.55)
        for j in range(6):
            tree(s*(24+6*j),212,rng.uniform(8,11))
    # White gateway seen beyond lawns. Conceptual span and thickness.
    def arc(k,r,v):
        a=k*pi/64
        return axis(r*cos(a),215+v,.25+r*S*sin(a))
    for j in range(64):
        for outer,inner,depth in [(18,15,1.4),(18.03,17.79,1.53),(15.26,14.98,1.51)]:
            corners = [(j,outer),(j+1,outer),(j+1,inner),(j,inner)]
            rings('Gateway','fffdf6',[arc(k,r,-depth) for k,r in corners],
                  [arc(k,r,depth) for k,r in corners])
        if j%2:
            for v in (-.72,.72):
                beam('Downlight','a99980',arc(j,15.02,v),arc(j,14.94,v),.115,.115,8)
    for s in (-1,1):
        for i in range(7):
            x = s*(14.5-i*.65)
            for d in (-.33,.33):
                beam('GateBarrier','6d7776',axis(x+d,215,.22),axis(x-d,215,1.47),.054)
        box('GateRail','858e8d',s*12.55,215,4.6,.14,1.44,.09)
    campus_wings(box)
    # Repeated facade types based on the aerial, no inferred room interiors.
    for it in items:
        n=it['name']; h=it['height']
        if n=='Library':
            it['color']='cdb292'
        if not n.startswith(('North','T5','T6','T7','South','Lakefront')):continue
        p=[Vector(a) for a in it['outline']]
        center=sum(p,Vector((0,0)))/4
        w=(p[1]-p[0]).length/S; d=(p[2]-p[1]).length/S
        dorm=n.startswith(('North','T'))
        f=frame(1250+center.x/S,730-center.y/S,0 if dorm else -24)
        if n in ('T6','T7'):
            residence(it, box, f, w, d)
            continue
        it['color']='d1b18a' if n in ('South1','South2') else 'e7d8bd'
        floors=round(h/(3.72 if dorm else 4.15))
        step=h/floors
        box(n+'Base','81594d',0,0,w+.16,d+.16,.02,step-.05,f)
        if n == 'Lakefront' or (n in ('South5','South6') and d<w):
            # Narrow return windows and recessed corner glazing along the lake.
            for side in (-1,1):
                for j in range(round(d/2.5)):
                    y = (j+.5)*d/round(d/2.5)-d/2
                    for k in range(floors):
                        box('EndLight','364958',side*(w/2+.04),y,.09,1.04,
                            k*step+.67,step-.99,f)
            if n == 'Lakefront' and w > 102:
                for side in (-1,1):
                    x = side*(w/2-6)
                    box('BlueTower','dec298',x,d/2,9,7.8,0,h+7,f)
                    box('CornerGlass','304752',x,d/2+3.94,4.8,.16,.5,h+2,f)
                    for dx in (-1.2,0,1.2):
                        box('CornerFrame','b69c77',x+dx,d/2+4.06,.14,.16,.5,h+2,f)
                    def tower_ring(z,half):
                        return [f(x+i*half,d/2+j*half*.86,z)
                                for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
                    rings('TowerRoof','33567a',tower_ring(h+7,5),tower_ring(h+9.6,3))
                box('Portico','38444c',0,d/2+3,20,7,7.8,.68,f)
                for x in (-9,-4,4,9):
                    box('PorticoPost','55504a',x,d/2+5.5,.55,.55,.1,7.7,f)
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
