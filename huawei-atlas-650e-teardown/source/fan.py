"""Hot-swap fan module, 96 x 109 mm face. Origin at the middle of the face, body runs towards +Y."""
from common import *
W_, H_ = 47.6, 54.2; O = (0, 0, 0)
FACE = ('Fan grille', 'Grille screws', 'Release tab', 'Front blades', 'Front hub', 'Fan housing')
def fan():
    c = Comp('FAN', 'Fan module'); c.group('Grille', (0, -150, 0), 0, .55); c.group('Front rotor', (0, -85, 0), .1, .7); c.group('Front motor', (0, -38, 0), .2, .8); c.group('Housing'); c.group('Rear motor', (0, 45, 0), .2, .8); c.group('Rear rotor', (0, 85, 0), .1, .75); c.group('Rear guard', (0, 135, 0), 0, .6)
    pl = rrect(-W_, -H_, W_, H_, 1.6); oc = cham(-43.6, -48, 43.6, 48, 19)
    b = B(); hexplate(b, pl, oc, 7.5, 0, 1.6, 'shell2'); [b.box(*sorted((s*W_, s*(W_-1.4))), 1.6, 12, -H_+2, H_-2, 'shell2') for s in (-1, 1)]; [b.box(-W_+2, W_-2, 1.6, 12, *sorted((s*H_, s*(H_-1.4))), 'shell2') for s in (-1, 1)]; c.part('Grille', 'Fan grille', b, 0, 'Hexagonal holes keep fingers out and block the least air.')
    b = B(); [recess_screw(b, a*42.2, 0, e*48.8, 2.1) for a in (-1, 1) for e in (-1, 1)]; c.part('Grille', 'Grille screws', b, 0, recalc=True)
    b = B(); b.prism(rrect(-3, -11, 1.6, 11, 1), -1.8, .2, 'black'); [b.box(-1.8, .8, -2.2, -1.8, i*3-.6, i*3+.6, 'black') for i in range(-2, 3)]; b.xform(Matrix.Translation((W_-1.8, 0, 4))); c.part('Grille', 'Release tab', b, .2, 'Squeeze it and the whole fan slides out while the server keeps running.')
    # housing
    b = B(); sq = rrect(-46, -52, 46, 52, 5); [b.prism(sq.difference(circ(0, 0, 45.2, 64)), a, e, 'fanblk') for a, e in ((13, 17), (71, 75))]; ringlathe(b, [(45.2, 13), (46.4, 13), (46.4, 75), (45.2, 75), (45.2, 13)], 'fanblk', O, 1, 64)
    [b.box(a*46-2*(a > 0)-0, a*46+2*(a < 0), 17, 71, e*52-(9 if e > 0 else 0), e*52+(9 if e < 0 else 0), 'fanblk') for a in (-1, 1) for e in (-1, 1)]
    for i in range(9):                                      # fixed vanes between the two rotors straighten the air
        e = B(); e.box(17, 45.6, 41, 47, -.7, .7, 'fanblk'); b.join(e, Matrix.Rotation(2*pi*i/9+.2, 4, 'Y'))
    b.cyl((0, 41, 0), 18, 6, 'fanblk', n=40); c.part('Housing', 'Fan housing', b, .25, 'Fixed vanes in the middle untwist the air between the two rotors.')
    b = B(); b.box(-13, 13, 70, 80, -51.6, -43, 'black'); [b.box(-10+i*3, -8.6+i*3, 80, 80.3, -49, -45.4, 'gold') for i in range(7)]; [b.box(-30, -13, 73, 75.6, z, z+1.6, k) for z, k in ((-50.4, 'wred'), (-48.2, 'black'), (-46, 'wyellow'))]; c.part('Housing', 'Blind-mate connector', b, .2, 'Plugs in by itself when the module slides home. Pin layout is illustrative.')
    for nm, y, d, n in (('Front', 18, 1, 7), ('Rear', 52, -1, 5)):
        G = nm+' rotor'; ob = c.part(G, nm+' blades', blades(n, 18.6, 44, 26*d, 46, 40, y+1, y+19, 1.5, 'fanblk', ns=7, nt=5), 0, 'Swept blades push the air.' if d > 0 else 'Turns the other way. Two opposite rotors make the high pressure that dense servers need.', origin=O, recalc=True, smooth=60); ob['spin'] = d
        f = y if d > 0 else y+20; b = B(); ringlathe(b, [(.01, 0), (16, 0), (18, .7), (19, 2.4), (19, 17), (17.6, 17), (17.6, 2.6), (.01, 2.6)][::-1], 'hub', (0, f, 0), d, 48); prim(b, circ(0, 0, 9, 32), -.12, 0, 'shell2', (0, f, 0), d); [prim(b, affinity.rotate(rrect(10, -1.1, 15, 1.1, 1), a, origin=(0, 0)), -.15, .1, 'dark', (0, f, 0), d) for a in range(0, 360, 60)]; ob = c.part(G, nm+' hub', b, 0, 'Holds the ring magnet that the coils pull round.', origin=O, recalc=True); ob['spin'] = d
        b = B(); a, e = (23, 35) if d > 0 else (54, 66); stator(b, a, e, 5, 15.6, 9, 7, .55); b.cyl((0, a-3, 0), 1.6, e-a+6, 'steel', n=20); b.cyl((0, a-1.5, 0), 4, e-a+3, 'brass', n=28); c.part(nm+' motor', nm+' motor coils', b, 0, 'Nine coils of copper wire on a steel core. Illustrative.', origin=O)
        b = B(); b.prism(circ(0, 0, 15, 40).difference(circ(0, 0, 4.4, 24)), *((38, 39.4) if d > 0 else (49, 50.4)), 'subst'); yy = 38 if d > 0 else 50.4; s = -1 if d > 0 else 1; [b.box(x-1.8, x+1.8, *sorted((yy, yy+s*1.2)), z-1.4, z+1.4, 'chip') for x, z in ((10, 0), (-9, 4), (0, -10))]; [smd(b, 11*cos(t), 11*sin(t), .8, .5, *sorted((yy, yy+s*.7)), 'ceramic') for t in np.linspace(.6, 2.6, 7)]; c.part(nm+' motor', nm+' motor board', b, 0, 'Switches the coils in turn. Illustrative.')
    b = B(); [ringlathe(b, [(r+.75*cos(t*pi/4), .75*sin(t*pi/4)) for t in range(9)], 'nickel', (0, 78, 0), 1, 56) for r in (12, 20, 28, 36, 44)]
    for i in range(4): e = B(); e.cyl((10, 79, 0), .85, 48, 'nickel', 'x', 8); e.cyl((56, 76, 0), 2.2, 2, 'nickel', 'y', 14); b.join(e, Matrix.Rotation(pi/4+i*pi/2, 4, 'Y'))
    c.part('Rear guard', 'Wire guard', b, 0, 'Steel rings protect cables from the blades.', recalc=True)
    return c
