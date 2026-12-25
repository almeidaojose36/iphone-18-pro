"""Rear of the server, drawn facing the viewer and turned round by build.py. The rear face is y = -430 here.
The exhaust grille is traced from the rear figure in NVIDIA's DGX B200 user guide (dgx-b200-rear-panel-modules.png, about 1 mm per pixel); the frame and fans follow the rear photo."""
from common import *
FANR = [(FX(x), FZ(y)) for y in (237, 377, 556) for x in COLS]; PSUX = [181, 314, 446.5, 578, 710, 842]; TRAYZ = -112.7
def roundmesh(b, area, keep, p, r, y, m):
    """one thin sheet of round holes in vertical staggered columns, pitch p, hole radius r. Returns the outline it covers, so a border can meet it exactly"""
    x0, z0, x1, z1 = area; dx = p*.866; n = int((x1-x0)/dx/2)*2+1; k = int((z1-z0)/p); xc, zc = (x0+x1)/2, (z0+z1)/2; R = p/math.sqrt(3); V, F, C = [], [], []
    for i in range(n):
        for j in range(k+1-i % 2):
            cx, cz = xc+(i-(n-1)/2)*dx, zc+(j-(k-i % 2)/2)*p; O = [(cx+R*cos(a*pi/3), cz+R*sin(a*pi/3)) for a in range(6)]; h = Polygon(O)
            if h.intersects(keep): continue
            C.append(h.buffer(.004, join_style=2)); o = len(V); V += [(x, y, z) for x, z in O]+[(cx+r*cos(a*pi/6), y, cz+r*sin(a*pi/6)) for a in range(12)]; F += [(o+a, o+(a+1) % 6, o+6+(2*a+2) % 12, o+6+2*a+1, o+6+2*a) for a in range(6)]
    b.add(V, F, m); return unary_union(C)
def rear(FAN):
    c = Comp('REAR', 'Rear panel and fans'); E = 'Rear frame'; c.group(E); G = 'Exhaust grille'; c.group(G, (0, -260, 0), 0, .7); c.group('Exhaust fans', (0, 190, 0), .1, .9); y = YF
    z0, z1 = FZ(651)+.3, FZ(147); pl = rrect(-212.4, z0, 212.4, z1, 1); LP = rect(-20, z0-1, 20, z0+28)
    b = B(); cov = roundmesh(b, (-197.5, z0+5, 197.5, z1-5), LP, 5.1, 2.1, y, 'psuface'); c.part(G, 'Exhaust mesh', b, 0, 'Thousands of small round holes. All the heat of the eight GPUs leaves through here.')
    b = B(); sheet_axis(b, pl.difference(cov), y, y+1.6, 'psuface'); [b.box(*sorted((s*212.4, s*211.2)), y+1.6, y+3.6, z0+1, z1-1, 'psuface') for s in (-1, 1)]; [b.box(-211.2, 211.2, y+1.6, y+3.6, *q, 'psuface') for q in ((z1-2.2, z1-1), (z0+1, z0+2.2))]; c.part(G, 'Exhaust panel', b, 0, 'Plain steel sheet, as in NVIDIA\'s guide. It is the rear of the GPU tray.')
    b = B()
    for s in (-1, 1): x, z = s*12.1, z0+20; b.prism(rrect(x-6.6, z-6.4, x+6.6, z+6.4, 1), y-1.2, y, 'psuface'); ringlathe(b, [(3.4, 0), (5.3, 0), (5.3, 4), (4.8, 4.5), (3.7, 4.5), (3.4, 4), (3.4, 0)], 'lime', (x, y-1.2, z), -1, 32); screw(b, x, y-3.4, z, 3.4, 'steel')
    c.part(G, 'Green thumbscrews', b, 0, 'Loosen these two to release the GPU tray levers.', recalc=True)
    b = B(); [b.box(*sorted((s*2.2, s*4)), y-4.4, y-.05, z0+1.4, z0+26.5, 'psuface') for s in (-1, 1)]; [b.box(*sorted((s*4, s*44)), y-4.4, y-.05, z0+1.4, z0+3, 'psuface') for s in (-1, 1)]; c.part(G, 'GPU tray levers', b, 0, 'Two levers push the GPU tray home and pull it out again.')
    for i, (x, z) in enumerate(FANR): embed(c, 'Exhaust fans', FAN, ('Front blades', 'Front hub', 'Fan housing', 'Front motor coils', 'Rear hub', 'Rear blades', 'Blind-mate connector'), Matrix.Translation((x, y-4, z)), f'Exhaust fan {i+1}')
    op = [rect(-211.5, TRAYZ-41.8, 212.6-.4, TRAYZ+41.8)]+[rect(FX(px)-w/2, FZ(py)-h/2, FX(px)+w/2, FZ(py)+h/2) for (px, py), w, h in [((p, 862), 66, 58.6) for p in PSUX]]
    b = B(); sheet_axis(b, rect(-214, -221, 214, FZ(651.5)).difference(unary_union(op)), y+1.2, y+3.2, 'shell'); sheet_axis(b, rect(-214, FZ(651.5), 214, 221).difference(rect(-206, FZ(645), 206, 214)), y+4, y+6, 'shell'); [b.box(-214, 214, y+1.2, y+18, *q, 'shell') for q in ((219.6, 221), (-221, -219.6), (FZ(804.5)-.6, FZ(804.5)+.6), (FZ(652)-.6, FZ(652)+.6))]; [b.box(*sorted((s*214, s*212.6)), y+1.2, y+18, -221, 221, 'shell') for s in (-1, 1)]; c.part(E, 'Rear frame', b, .15, 'Openings for the motherboard tray and six power supplies.')
    return c
