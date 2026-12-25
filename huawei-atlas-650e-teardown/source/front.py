"""Front of the server, traced from the front photo. Coordinates are those of the whole server: the rack ears' face is y = -450."""
from common import *
import fan as fanmod, drive as drivemod
COLX, FANZ = [FX(p) for p in (311.5, 445, 579, 713)], [FZ(355), FZ(503.5)]
BAYX = [FX(p) for p in (312.5, 446, 580, 713.5)]; BAYZ = [FZ(p) for p in (600, 635, 670)]
def front(FAN, DRV):
    c = Comp('FRONT', 'Front panel'); E = 'Rack ears and red frame'; c.group(E, (0, 0, 0)); c.group('Upper air door', (0, -360, 60), 0, .7); c.group('Lower air door', (0, -360, -40), 0, .7); c.group('Upper drives', (0, -200, 60), .1, .85); c.group('Fan modules', (0, -260, 0), .1, .85); c.group('Front drives', (0, -330, -10), .15, .9); C_ = 'Drive cage'; c.group(C_, (0, 190, 0), .2, .9)
    y = YF
    # ---- ears, handles, red frame
    b, k, m = B(), B(), B()
    for s in (-1, 1):
        g = FR(185, 101, 224.5, 921, 3).difference(unary_union([rrect(FX(200.5)-6.2, FZ(p)-4, FX(200.5)+6.2, FZ(p)+4, 3.9) for p in (162, 387, 638, 861)]+[circ(FX(200.5), FZ(p), 2, 18) for p in (187, 836)])); g = g if s < 0 else affinity.scale(g, -1, 1, origin=(0, 0)); sheet_axis(b, g, y, y+3.5, 'ear')
        b.box(*sorted((s*241, s*238.6)), y+3.5, y+36, -310, 310, 'ear'); b.box(*sorted((s*219, s*221.4)), y+3.5, y+36, -310, 310, 'ear')
        x = s*230.5; pipe(k, [(x, y+3, FZ(596)), (x, y-37, FZ(596)), (x, y-37, FZ(428)), (x, y+3, FZ(428))], 6.6, 'satin', 20, 20, 7)
        for p in (596, 428): ringlathe(k, [(6.8, 0), (9.4, 0), (9.4, 1.4), (8.6, 2.2), (6.8, 2.2), (6.8, 0)], 'steel', (x, y, FZ(p)), -1, 28); k.cyl((x, y+3.5, FZ(p)), 7.4, 4, 'steel', n=6)
        for p in (187, 836): recess_screw(m, -s*FX(200.5)*-1, y, FZ(p), 2.2)
    c.part(E, 'Rack ears', b, .5, 'Bolt the 14U server to the front posts of a 19-inch rack.'); c.part(E, 'Pull handles', k, 0, 'Polished steel handles for sliding the server out.', recalc=True); c.part(E, 'Ear screws', m, 0, recalc=True)
    b = B(); ring = rect(-BW, -311, BW, 309.5).difference(rect(-208.4, -320, 208.4, 303.6)); b.prism(ring, y+2.5, y+44, 'redf'); c.part(E, 'Red frame', b, .7, 'The red anodised line that marks the front of the server.')
    b, k = B(), B(); outer = FR(229.4, 278.6, 794.6, 716); win = [rect(x-47.8, z-54.4, x+47.8, z+54.4) for x in COLX for z in FANZ]+[FR(244.5, 579, 779.5, 691)]; sheet_axis(b, outer.difference(unary_union(win)), y+4, y+6.5, 'shell'); b.box(-208.4, 208.4, y+6.5, y+44, FZ(281), FZ(279), 'shell'); b.box(-208.4, 208.4, y+6.5, y+44, FZ(716), FZ(714), 'shell'); b.box(-BW, BW, y+4, y+44, -311, FZ(918.6), 'shell')
    [b.box(*sorted((s*208.4, s*206.6)), y+6.5, y+44, -309, 303, 'shell') for s in (-1, 1)]; c.part(E, 'Centre frame', b, .25, 'Steel frame that holds the fans and drives.')
    [recess_screw(k, FX(p), y+4, FZ(q), 2.3) for p in (235.5, 788.5) for q in (305, 398, 461, 553, 600, 674)]; c.part(E, 'Frame screws', k, 0, recalc=True)
    b, k = B(), B()                                         # bar under the drives with two pull-out tabs
    b.prism(FR(247, 693.5, 777, 713, 1), y+2.6, y+4.2, 'shell2')
    for x0, x1, a, e in ((455, 555, 468, 540), (575, 675, 589, 661)): b.prism(outline(FR(x0, 695, x1, 711.5, 1.6), .8), y+1.9, y+2.6, 'shell'); b.prism(FR(a, 696.5, e, 710, .8), y+1.2, y+2.6, 'shell2'); [recess_screw(k, FX(p), y+2.6, FZ(703.5), 2.1) for p in (x0+5, x1-6)]
    [recess_screw(k, FX(p), y+2.6, FZ(703.5), 2.1) for p in (283, 302, 721, 741)]; recess_screw(k, FX(564.5), y+2.6, FZ(703.5), 1.1); c.part(E, 'Label tab bar', b, .3, 'Pull-out tabs carry the serial number labels.'); c.part(E, 'Tab bar screws', k, 0, recalc=True)
    # ---- upper door
    G = 'Upper air door'; strip = Polygon([(FX(a), FZ(b_)) for a, b_ in ((781, 276), (781, 176), (793.4, 153.5), (794.6, 153.5), (794.6, 276))]); b = B(); hexplate(b, FR(229.4, 113, 794.6, 277.6, 1.2).difference(strip.buffer(.3)), FR(251, 122.5, 770, 270), 8.05, y+2, y+4, 'shell2'); [b.box(FX(229.4)+.6, FX(794.6)-.6, y+4, y+16, z, z+1.4, 'shell2') for z in (FZ(277), FZ(115))]; c.part(G, 'Upper door panel', b, 0, 'Cool air enters here. The honeycomb is about three quarters open.')
    b = B(); b.prism(strip, y+.6, y+4, 'strip'); c.part(G, 'Status strip', b, .3, 'Silver strip with the status lights and the power button.')
    b = B(); x = FX(787.6)
    for p in (181, 194, 207): b.prism(rrect(x-1.6, FZ(p)-1.6, x+1.6, FZ(p)+1.6, .6), y+.4, y+.7, 'sled')
    for p in (220, 231, 242): b.cyl((x, y+.6, FZ(p)), 1.15, -.35, 'gled' if p == 220 else 'dark', n=16)
    z = FZ(254); b.prism(circ(x, z, 3.1, 28).difference(circ(x, z, 2.5, 28)), y+.2, y+.6, 'dark'); b.prism(circ(x, z, 1.4, 20).difference(circ(x, z, 1, 20)).difference(rect(x-.4, z, x+.4, z+3)).union(rect(x-.18, z, x+.18, z+1.6)), y+.3, y+.6, 'dark'); c.part(G, 'Status lights and power button', b, 0, 'Power, health and network lights above the power button.')
    # ---- lower door
    G = 'Lower air door'; L_ = [FR(a, 788, e, 845, 2.4) for a, e in ((344, 396.5), (628, 680.5))]; b = B(); hexplate(b, FR(229.4, 717, 794.6, 918, 1.2).difference(unary_union(L_)), FR(246, 726, 778, 907).difference(unary_union([q.buffer(2.6) for q in L_])), 8.05, y+2, y+4, 'shell2'); [b.box(FX(229.4)+.6, FX(794.6)-.6, y+4, y+16, z, z+1.4, 'shell2') for z in (FZ(917), FZ(720))]; c.part(G, 'Lower door panel', b, 0, 'Air intake for the processor board and the power supplies.')
    b = B(); hexmesh(b, FR(240, 728, 784, 906).difference(unary_union([q.buffer(9) for q in L_])), 6.2, y+15, 'fanblk', .4); c.part(G, 'Dust screen', b, 0, 'A finer second mesh catches dust.')
    b, k = B(), B()
    for q in L_:
        x0, z0, x1, z1 = q.bounds; b.prism(q.buffer(1.6).difference(q.buffer(-.5)), y+.9, y+3, 'black'); b.prism(q.buffer(-.4).difference(q.buffer(-1.4)), y+2, y+15, 'black'); b.prism(q, y+15, y+16, 'black'); k.prism(rrect(x0+4, z0+4, x1-4, z1-4, 1), y+8, y+15, 'shell'); xm = (x0+x1)/2-2; k.prism(rrect(xm-4.4, z0+3.4, xm+4.4, z1-3.4, 1.6), y+1.6, y+9, 'shell2')
    c.part(G, 'Latch surrounds', b, .3); c.part(G, 'Sliding latches', k, .7, 'Slide both latches to lift the door off.')
    # ---- fans and drives: linked copies
    for i, (z, x) in enumerate([(z, x) for z in FANZ for x in COLX]): embed(c, 'Fan modules', FAN, None, Matrix.Translation((x, y+3.2, z)), f'Fan {i+1}')
    for i, (z, x) in enumerate([(z, x) for z in [FZ(p) for p in (143.5, 179, 214.5, 250)] for x in BAYX]): embed(c, 'Upper drives', DRV, ('Carrier face', 'Release lever', 'Drive case'), Matrix.Translation((x, y+22, z)), f'Upper bay {i+1}')
    n = 0
    for r, z in enumerate(BAYZ):
        for q, x in enumerate(BAYX):
            if (r, q) in ((2, 1), (2, 2)): continue
            n += 1; embed(c, 'Front drives', DRV, None, Matrix.Translation((x, y+3.4, z)), f'Drive {n}')
    b, k = B(), B(); x, z = BAYX[1], BAYZ[2]; b.prism(rrect(x-47.5, z-12, x+47.5, z+12, 1), y+3.4, y+5.4, 'shell2'); b.box(x-47, x+47, y+5.4, y+110, z-11, z-10, 'galv'); [b.prism(outline(rrect(x+a, z-6, x+e, z+7.4, 1), .5), y+3.1, y+3.4, 'shell') for a, e in ((-43, -4), (4, 41))]
    [k.cyl((x+a, y+3.4, z+q_), 1.2, -.3, kk, n=14) for a, q_, kk in ((1.4, 4, 'dark'), (1.4, -3.4, 'dark'), (44, 4, 'dark'), (44, -3.4, 'dark'), (-30, -9.2, 'gled'), (-22, -9.2, 'gled'), (-14, -9.2, 'dark'))]
    x = BAYX[2]; hexplate(b, rrect(x-47.5, z-12, x+47.5, z+12, 1), rect(x-33, z-9, x+34, z+9), 5.6, y+3.4, y+5, 'shell2'); [recess_screw(k, x+a, y+3.4, z+e, 1.7) for a in (-41, 42) for e in (-5, 5)]; b.box(x-47, x+47, y+5.4, y+110, z-11, z-10, 'galv')
    c.part('Front drives', 'Management panel and vent module', b, 0, 'Two of the twelve positions hold a service panel and a vented module instead of drives.'); c.part('Front drives', 'Management lights and screws', k, 0, recalc=True)
    # ---- cage
    b = B(); f = FR(245.5, 580, 778.5, 690).buffer(.6, join_style=2); b.prism(outline(f, 1.5), y+2.4, y+118, 'galv'); [b.box(FX(p)-.8, FX(p)+.8, y+2.6, y+118, FZ(689), FZ(581), 'galv') for p in (379.4, 513, 646.6)]; c.part(C_, 'Lower drive cage', b, .1, 'Galvanised steel sleeves that guide each drive to its connector.')
    b = B(); [b.box(-204, 204, y+20, y+138, z_, z_+1, 'galv') for z_ in (FZ(270), FZ(124))]; [b.box(x_-.6, x_+.6, y+20, y+138, FZ(270), FZ(124), 'galv') for x_ in [-203.4, 203.4]+[(p+q)/2 for p, q in zip(BAYX, BAYX[1:])]]; c.part(C_, 'Upper drive cage', b, .1, 'Holds the sixteen upper bays seen through the door.')
    for nm, z0, z1, yy, rows in (('Lower', FZ(690), FZ(581), y+124, BAYZ), ('Upper', FZ(270), FZ(124), y+142.5, [FZ(p) for p in (143.5, 179, 214.5, 250)])):
        bx = (-203, z0, 203, z1); im = [art(*bx, GREEN, s, 5, [([(x_-20, (z0+z1)/2-20), (x_-20, (z0+z1)/2+20)], 16, 1.3) for x_ in BAYX], [], [], 120, 40) for s in (len(nm), 9)]; board_mat('bp'+nm, nm+' drive backplane', *bx, *im, GREEN['base']); b = B(); sheet_axis(b, rect(*bx).difference(unary_union([rrect(x_+22, r-6, x_+42, r+6, 3) for x_ in BAYX for r in rows])), yy, yy+2, 'bp'+nm); c.part(C_, nm+' drive backplane', b, 0, 'Links the drives to the processor board. Slots let the air through.')
        b = B(); 
        for x_ in BAYX:
            for r in rows: b.prism(rrect(x_-18, r-3.6, x_+18, r+3.6, 1).difference(rect(x_-16.4, r-.9-1.6, x_+16.4, r+.9-1.6)), yy-5, yy, 'black'); [b.box(x_-15+i*2, x_-13.8+i*2, yy-4.4, yy-3, r-2.6, r-2.4, 'gold') for i in range(15)]; [smd(b, x_-36+i*3, r+3, .6, 1.1, yy+2, yy+3, 'ceramic') for i in range(4)]
            for e in ((z0+z1)/2-24, (z0+z1)/2+24): b.box(x_-32, x_-6, yy+2, yy+11, e-4, e+4, 'black'); b.box(x_-30, x_-8, yy+11, yy+11.2, e-1.6, e+1.6, 'gold')
        c.part(C_, nm+' backplane connectors', b, .1, 'One socket per drive.', seg=1)
    return c
