"""Hot-swap fan module, 79 mm square face with a pull bar, traced from the front photo. Origin at the middle of the face, body runs towards +Y."""
from common import *
O = (0, 0, 0)
FACE = ('Fan grille', 'Pull bar', 'Grille screws', 'Front blades', 'Front hub', 'Fan housing')
INNER = ('Front motor coils', 'Front motor board', 'Rear motor coils', 'Rear motor board', 'Blind-mate connector', 'Wire guard')
def fan():
    c = Comp('FAN', 'Fan module'); c.group('Grille', (0, -130, 0), 0, .55); c.group('Front rotor', (0, -75, 0), .1, .7); c.group('Front motor', (0, -34, 0), .2, .8); c.group('Housing'); c.group('Rear motor', (0, 40, 0), .2, .8); c.group('Rear rotor', (0, 75, 0), .1, .75); c.group('Rear guard', (0, 118, 0), 0, .6)
    pl = rrect(-39.4, -39.4, 39.4, 39.4, 1.4); oc = cham(-34, -34, 34, 34, 13).buffer(-6).buffer(6); b = B(); hexplate(b, pl, oc, 4.3, 0, 1.4, 'shell2', .44); b.prism(outline(oc.buffer(1.8), 1.2), -.7, 0, 'shell2')
    [b.box(*sorted((s*39.4, s*38.2)), 1.4, 11, -38, 38, 'shell2') for s in (-1, 1)]; [b.box(-38, 38, 1.4, 11, *sorted((s*39.4, s*38.2)), 'shell2') for s in (-1, 1)]; c.part('Grille', 'Fan grille', b, 0, 'Hexagonal holes keep fingers out and block the least air.')
    b = B(); sec = [(0, 31), (-9, 31), (-13.4, 26.5), (-13.4, -26.5), (-9, -31), (0, -31), (0, -27.4), (-7.6, -27.4), (-10, -25), (-10, 25), (-7.6, 27.4), (0, 27.4)]; b.prism(poly(sec), -4.6, 4.6, 'blk', 'x'); c.part('Grille', 'Pull bar', b, .9, 'Pull it and the whole fan slides out while the server keeps running.', seg=3)
    b = B(); [recess_screw(b, a*34.4, 0, e*34.4, 2) for a in (-1, 1) for e in (-1, 1)]; c.part('Grille', 'Grille screws', b, 0, recalc=True)
    b = B(); sq = rrect(-38, -38, 38, 38, 4); [b.prism(sq.difference(circ(0, 0, 36.4, 56)), a, e, 'fanblk') for a, e in ((12, 15.5), (66, 69.5))]; ringlathe(b, [(36.4, 12), (37.4, 12), (37.4, 69.5), (36.4, 69.5), (36.4, 12)], 'fanblk', O, 1, 56)
    [b.box(*sorted((a*38, a*30.5)), 15.5, 66, *sorted((e*38, e*30.5)), 'fanblk') for a in (-1, 1) for e in (-1, 1)]
    for i in range(9): e = B(); e.box(13, 36.8, 38, 43.5, -.65, .65, 'fanblk'); b.join(e, Matrix.Rotation(2*pi*i/9+.2, 4, 'Y'))
    b.cyl((0, 38, 0), 14, 5.5, 'fanblk', n=36); c.part('Housing', 'Fan housing', b, .2, 'Fixed vanes in the middle untwist the air between the two rotors.', seg=1, ang=50)
    b = B(); b.box(-12, 12, 66, 75, -37.6, -30, 'black'); [b.box(-9.4+i*2.8, -8.1+i*2.8, 75, 75.3, -36, -32, 'gold') for i in range(7)]; [b.box(-27, -12, 67.5, 69.8, z, z+1.5, k) for z, k in ((-37, 'wred'), (-35, 'black'), (-33, 'wyellow'))]; c.part('Housing', 'Blind-mate connector', b, .2, 'Plugs in by itself when the module slides home. Pin layout is illustrative.')
    for nm, y, d, n in (('Front', 17, 1, 7), ('Rear', 48, -1, 5)):
        G = nm+' rotor'; ob = c.part(G, nm+' blades', blades(n, 14.6, 35.4, 26*d, 46, 40, y+1, y+17, 1.3, 'fanblk', ns=7, nt=5), 0, 'Swept blades push the air.' if d > 0 else 'Turns the other way. Two opposite rotors make the high pressure that a dense server needs.', origin=O, recalc=True, smooth=60); ob['spin'] = d
        f = y if d > 0 else y+18; b = B(); ringlathe(b, [(.01, 0), (12.6, 0), (14.2, .7), (15, 2.2), (15, 15.5), (13.8, 15.5), (13.8, 2.4), (.01, 2.4)][::-1], 'hub', (0, f, 0), d, 44); prim(b, circ(0, 0, 7.4, 32), -.12, 0, 'shell2', (0, f, 0), d); [prim(b, affinity.rotate(rrect(8.2, -.9, 12, .9, .8), a, origin=(0, 0)), -.15, .1, 'dark', (0, f, 0), d) for a in range(0, 360, 60)]; ob = c.part(G, nm+' hub', b, 0, 'Holds the ring magnet that the coils pull round.', origin=O, recalc=True); ob['spin'] = d
        b = B(); a, e = (21.5, 32) if d > 0 else (51, 61.5); stator(b, a, e, 4.2, 12.4, 9, 7, .45); b.cyl((0, a-3, 0), 1.4, e-a+6, 'steel', n=20); b.cyl((0, a-1.5, 0), 3.3, e-a+3, 'brass', n=28); c.part(nm+' motor', nm+' motor coils', b, 0, 'Nine coils of copper wire on a steel core. Illustrative.', origin=O)
        b = B(); b.prism(circ(0, 0, 12, 40).difference(circ(0, 0, 3.7, 24)), *((34.5, 35.8) if d > 0 else (46, 47.3)), 'subst'); yy = 34.5 if d > 0 else 47.3; s = -1 if d > 0 else 1; [b.box(x-1.6, x+1.6, *sorted((yy, yy+s*1.1)), z-1.2, z+1.2, 'chip') for x, z in ((8, 0), (-7, 3.6), (0, -8))]; [smd(b, 9*cos(t), 9*sin(t), .7, .45, *sorted((yy, yy+s*.7)), 'ceramic') for t in np.linspace(.6, 2.6, 6)]; c.part(nm+' motor', nm+' motor board', b, 0, 'Switches the coils in turn. Illustrative.')
    b = B(); [ringlathe(b, [(r+.7*cos(t*pi/4), .7*sin(t*pi/4)) for t in range(9)], 'nickel', (0, 72.5, 0), 1, 48) for r in (10, 17, 24, 31, 36)]
    for i in range(4): e = B(); e.cyl((8, 73.4, 0), .8, 38, 'nickel', 'x', 8); e.cyl((46, 70, 0), 2, 2, 'nickel', 'y', 14); b.join(e, Matrix.Rotation(pi/4+i*pi/2, 4, 'Y'))
    c.part('Rear guard', 'Wire guard', b, 0, 'Steel rings protect cables from the blades.', recalc=True)
    return c
