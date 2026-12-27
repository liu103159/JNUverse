"""Approximate the lakeside steps and two public artworks from campus photos."""
from math import cos, sin, pi

from campus_axis import S


def plaza(box, rings, beam, axis):
    # Leave flat aisles from both bridges to the road. Two flights have a shared landing.
    box('Square', 'd6cfc1', 0, 52.5, 70, 31, .12, .085)
    for x in range(-30,31,5):
        box('Inlay','a99d91',x,52.5,.22,31,.205,.015)
    for i in range(6):
        box('Inlay','b1a698',0,40+5*i,70,.2,.222,.015)
    for side in (-1,1):
        for flight in (0,1):
            for j in range(5):
                level = .245 + .15*(flight*5+j+1)
                v = 46 + flight*5 + (j+.5)*.4
                for u in (10,19):
                    box('PlazaTread','ded7c9',side*u,v,7,.4,.2,level-.2)
            z = .245 + .75*flight
            box('StoneBed','c9bdab',side*14.5,48.5+5*flight,2,5,.19,z+.75)
            box('LowHedge','58803c',side*14.5,48.5+5*flight,1.8,4.88,z+.94,.38)
        box('HalfLanding','c6bdaa',side*14.5,49.5,16,3,.2,.795)
        box('Garden','61833d',side*19,42,3.1,5,.2,.56)
    box('UpperPlaza','d6cfc1',0,56.5,45,7,.2,1.545)
    for u in range(-20,21,5):
        box('UpperInlay','a99d91',u,56.5,.16,7,1.745,.015)
    # Blend the estimated upper level into the existing flat road.
    ends = [(-22.5,68),(22.5,68),(22.5,60),(-22.5,60)]
    rings('Slope','d6cfc1',[axis(x,y,.19) for x,y in ends],
          [axis(x,y,.245+(68-y)*1.5/8) for x,y in ends])
    box('GardenWall','c5b9a6',0,49.5,13,7,.2,1.58)
    box('Garden','5c853d',0,49.5,12.75,6.8,1.78,.36)
    for side in (-1,1):
        for j in range(23):
            x = (j-11)*.52
            y = 49.5+side*3.1
            box('Shrub','427034' if j%3 else '688e41',x,y,.52,.59,2.1,.28+.08*cos(j*4))
            for dx in (-.15,.12):
                beam('Flowers','e5764b' if j%2 else 'b33945',
                     axis(x+dx,y,2.28),axis(x+dx,y+.08,2.48+.08*sin(j)),.05,.12)
    box('Plinth','252932',0,50,6,3.8,2.14,1.23)
    box('Plinth','343d42',0,50,4.65,3.2,3.37,.42)
    silver = 'd9e1e4'
    profile = [(3.79,1.94),(3.96,1.94),(4.21,.8),(4.38,.53),(5.1,.83),
               (6.2,1.32),(7,1.38),(7.8,1.09),(8.27,.88),(9,1.1),(10.1,.9)]
    for (z0,r0),(z1,r1) in zip(profile,profile[1:]):
        beam('MirrorVase',silver,axis(0,50,z0),axis(0,50,z1),r0,r1,32)

    # Each radial figure has a torso, two arms and two pointed legs.
    for tier,(n,z,tilt) in enumerate([(12,7.65,.02),(14,8.87,.24),(11,9.24,.58),
                                     (9,9.5,.91),(6,9.8,1.21)]):
        for i in range(n):
            a = 2*pi*i/n + tier*.69
            angle = tilt+.065*sin(3*a)
            color = ('bc2230','d52b35','cf2739')[i%3]

            def point(t, offset=0, rise=0):
                r = (.78+t*cos(angle))/S
                return axis(r*cos(a)-offset*sin(a)/S,50+r*sin(a)+offset*cos(a)/S,
                            z+t*sin(angle)+rise)

            def limb(start,end,r,t):
                beam('RedTree',color,point(*start),point(*end),r,t,8)

            limb((0,),(.7,),.27,.32)
            limb((.56,),(2.47,),.42,.29)
            for s in (-1,1):
                limb((.95,s*.29),(1.78,s*.66,.16),.16,.12)
                limb((1.78,s*.66,.16),(2.79,s*.6),.12,.07)
                knee = (3.73,s*.29,.12+s*.17)
                ankle = (5.05,s*.41,.35+s*.18)
                limb((2.28,s*.16),knee,.235,.15)
                limb(knee,ankle,.155,.087)
                limb(ankle,(5.46,s*.45,.23+s*.18),.105,.04)


def lawn_art(mesh, axis):
    # Swept bends with flat ends, arranged in a long hedge enclosure.
    for i,color in enumerate(('c32949','e76641','c41d57','dd356a','f48144','bb213f')):
        for s in (-1,1):
            def path(t):
                a = s*(t*1.45*pi+i*.93)
                return axis(1.12*sin(a),151+i*5+1.65*cos(a)+s*.34,
                            .96+t*4.1+.68*sin(t*2*pi))
            # Transport the section along the bend to avoid gaps at each elbow.
            points = []
            faces = [tuple(reversed(range(12)))]
            for j in range(33):
                t = j/32
                tangent = (path(t+.001)-path(t-.001)).normalized()
                if not j:
                    normal = tangent.orthogonal().normalized()
                lateral = tangent.cross(normal).normalized()
                normal = lateral.cross(tangent)
                center = path(t)
                for k in range(12):
                    a = k*pi/6
                    points.append(center+.52*(normal*cos(a)+lateral*sin(a)))
                    if j:
                        p = j*12+k
                        q = j*12+(k+1)%12
                        faces.append((p-12,q-12,q,p))
            faces.append(tuple(range(32*12,33*12)))
            mesh('ArtMarkers',color,points,faces)
