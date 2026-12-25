"""Lower doors: mesh, paint and a carbon inner shell in one piece, swinging up from the front. Origin = hinge."""
from body import *
from mech import eye
DP = (1022., -565., 987.); DAX = (1., -.57, -.96); DANG = 83.          # found by a search for a swing that clears the front wing and the cabin
DRIM = RIM.intersection(rect(DFZ[0][0]+6, 0, DRZ[0][0]-6, 9999)); DLIN = LID.top
def door(k=1):
    n = 'left' if k > 0 else 'right'; c = Comp('DOOR'+('L' if k > 0 else 'R'), 'Lower door, '+n); G = c.group; O = tuple(-q*(k if i == 0 else 1) for i, q in enumerate(DP)); fl = (lambda s: s) if k > 0 else mirrored
    G('Door skin', (k*230, 0, 0), 0, .8)['shell'] = 1; G('Door mesh', (k*230, 0, 160), 0, .8)['shell'] = 1; G('Inner frame', (0, 0, 0), 0, 1); G('Lining', (k*-260, 0, 0), .1, .9); G('Hinge and strut', (0, -240, 0), .1, .9); G('Latch and handle', (k*-120, 150, 60), .1, .9)
    def pp(g, nm, f, note=''): s = Sheet(); f(s); place_sheet(c, g, nm, fl(s).shift(O), note)
    def bp(g, nm, b, bev=0, note='', **q): b = b if k > 0 else mirrored(b); b.v = [(x+O[0], y+O[1], z+O[2]) for x, y, z in b.v]; c.part(g, nm, b, bev, note, **q)
    pp('Door skin', 'Painted skin', lambda s: panel(s, WALL, DWALL.buffer(-GAP), 'paint', 16, 'paintin', cell=(24, 20)), 'Satin graphite, flush with the body.')
    D = DLID.buffer(-GAP); rb = RIB.intersection(D); pp('Door mesh', 'Door mesh', lambda s: [lattice(s, LID, big2(q.difference(rb.buffer(.05))), 'meshm') for q in (D.intersection(TOPZ), D.difference(TOPZ))], 'The mesh carries on across the door, so the grid lines run unbroken.')
    pp('Door mesh', 'Shoulder rib', lambda s: panel(s, LID, rb, 'meshm', 24, 'meshm', off=1.2, cell=(24, 8), roll=1.5), 'Lines up with the rib on the body.')
    pp('Door mesh', 'Cabin rim section', lambda s: panel(s, LID, DRIM, 'rim', 46, 'dark', off=5, cell=(24, 13), roll=6), 'This part of the rim lifts with the door, so nothing blocks the way in.')
    # inner carbon shell: a stiff box behind the skin
    W_ = DWALL.buffer(-26); lo = W_; pp('Inner frame', 'Carbon inner shell', lambda s: panel(s, WALL, lo, 'carbong', 46, 'carbong', off=-24, cell=(30, 26), roll=6), 'Hollow carbon box that gives the door its strength.')
    pp('Inner frame', 'Mesh backing frame', lambda s: panel(s, LID, outline(D.buffer(-3), 34), 'carbong', 26, 'carbong', off=-24, cell=(26, 22), roll=4), 'Frame behind the mesh.')
    b = B()
    for y in (-430, -150, 150, 430): x = 1000; zt = lidz(np.array([880.]), np.array([float(y)]))[0]; sweep(b, spline([(930, y, 900), (955, y, 980), (935, y, 1050), (880, y, zt-62), (790, y, lidz(np.array([790.]), np.array([float(y)]))[0]-58)], 14), [(-12, -8), (12, -8), (12, 8), (-12, 8)], 'carbong', up=(0, 1, 0))
    bp('Inner frame', 'Carbon ribs', b, 0, 'Join the lower box to the mesh above it.', recalc=True)
    # lining
    LN = W_.buffer(-22).buffer(-30).buffer(30); pp('Lining', 'Leather lining', lambda s: panel(s, FLIP, LN, 'leatherb', 14, off=76, cell=(24, 22), roll=8, back=False), 'Dark navy leather, as on the far door in the interior photo.')
    ip = LN.buffer(-46).buffer(-30).buffer(30); pp('Lining', 'Blue piping', lambda s: panel(s, FLIP, LineString(list(ip.exterior.coords)).buffer(1.8), 'stitch', 3, off=78, cell=(14, 14), roll=.6, back=False), 'Thin blue line in the lining.')
    ym = 40; b = B(); sweep(b, spline([(905, -150, 760), (868, -140, 768), (858, -60, 776), (858, 60, 780), (868, 140, 776), (905, 150, 768)], 10), [(11*cos(a), 16*sin(a)) for a in np.arange(14)*pi/7], 'carbong'); bp('Latch and handle', 'Grab handle', b, 0, 'Pull the door shut with this.', recalc=True)
    b = B(); b.prism(rrect(560, 690, 612, 772, 8, 3), 920, 950, 'black_metal', 'x'); b.prism(rrect(574, 712, 628, 736, 4, 3), 926, 944, 'nickel', 'x'); [b.cyl((919, y, z), 5, 3, 'steel', 'x', 6) for y in (570, 602) for z in (700, 762)]; bp('Latch and handle', 'Latch', b, .8, 'Locks onto a steel striker on the body.')
    b, m = B(), B()
    for z in (620, 800): b.prism(rrect(-606, z-42, -520, z+42, 10, 4), 916, 936, 'nodea', 'x'); [m.cyl((915, y, z+q), 6.5, -5, 'steel', 'x', 6) for y in (-560, -534) for q in (-24, 24)]; b.cyl((926, -592, z-46), 15, 92, 'nickel', 'z', 28)
    bp('Hinge and strut', 'Hinge plates', b, 1, 'Machined aluminium with four bolts each, as on the open door in the photo.'); bp('Hinge and strut', 'Hinge bolts', m, .4, 'Steel bolts.')
    b = B(); p, q = (900, -540, 560), (900, -300, 860); along(b, p, q, [(.01, 0), (11, 0), (11, 230), (9, 234), (.01, 234)], 'black_metal', 28); along(b, p, q, [(.01, 230), (5, 230), (5, 380), (.01, 380)], 'nickel', 20); eye(b, p, 10, 16, 'x'); eye(b, q, 10, 16, 'x'); bp('Hinge and strut', 'Gas strut', b, .3, 'Compressed gas helps lift the door and holds it open.', recalc=True)
    return c
class _F: pass
FLIP = Grid(WALL.a, WALL.b, WALL.P, None); FLIP.N = -WALL.N; FLIP.sg = -WALL.sg; FLIP.P = WALL.P
from mech import along
