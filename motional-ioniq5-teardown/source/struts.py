"""Gas struts in two halves that aim at each other while a panel turns."""
from body import *
cabz = lambda x, y: float(C.at(y, C.top([(abs(x), y)])[0, 1])[0][0, 2])
TX = 676.; TL = (1330., cabz(TX, 1330)-66); TP = (1790., cabz(TX, 1790)-74); TANG = 72.          # tailgate strut: side, body end, tailgate end, opening angle
def pair_(key, nm, L, P, tube, note):
    """L = body end, P = moving end (y, z), closed. The tube turns about the body end, the rod about the moving end"""
    d = (Vector((0, *P))-Vector((0, *L))); n = d.length; d.normalize(); a = Comp(key+'A', nm+', cylinder'); a.group('Cylinder', (0, 0, 120)); b = B(); t = n-34; rod(b, d*8, d*t, 9.5, 'arm', 28); rod(b, d*t, d*(t+6), 9.5, 'rubber', 28, 7); b.cyl((-9, 0, 0), 11, 18, 'trimdk', 'x', 24); a.part('Cylinder', 'Gas cylinder', b, .4, note)
    r = Comp(key+'B', nm+', rod'); r.group('Rod', (0, 0, 120)); b = B(); rod(b, -d*8, -d*(n-26), 4.6, 'nickel', 24); b.cyl((-9, 0, 0), 10, 18, 'trimdk', 'x', 24); r.part('Rod', 'Polished rod', b, 0, 'Slides out as the panel opens.'); return a, r
hood_struts = lambda: pair_('STRUT', 'Hood strut', HL_, HP_, 0, 'Compressed gas holds the hood up.')
tail_struts = lambda: pair_('TSTRUT', 'Tailgate strut', TL, TP, 0, 'Holds the tailgate up.')
def drive_(a, panel_, rodpart, up, win, ctrl, H0, L, P, ang, prop, hw):
    py, pz, ly, lz = P[0]-H0[1], P[1]-H0[2], L[0]-H0[1], L[1]-H0[2]; c0 = math.atan2(lz-pz, ly-py); a.rotation_mode = 'XYZ'; a['strut'] = [py, pz, ly, lz, radians(ang), float(rodpart)]; a['open'] = prop; a['hwin'] = list(hw)
    def dv(path, i, ex):
        a.driver_remove(path, i); d = a.driver_add(path, i).driver; d.type = 'SCRIPTED'
        for n, o, p in (('t', panel_, 'rotation_axis_angle[0]'), ('e', ctrl, '["explode"]')): v = d.variables.new(); v.name = n; v.targets[0].id = o; v.targets[0].data_path = p
        d.expression = ex
    dv('rotation_euler', 0, f'atan2({lz:.2f}-({py:.2f}*sin(t)+{pz:.2f}*cos(t)),{ly:.2f}-({py:.2f}*cos(t)-{pz:.2f}*sin(t)))-({c0:.5f})')
    if rodpart: dv('location', 1, f'({H0[1]}+{py:.2f}*cos(t)-{pz:.2f}*sin(t))*{U}'); dv('location', 2, f'({H0[2]}+{py:.2f}*sin(t)+{pz:.2f}*cos(t)+{up}*smoothstep({win[0]},{win[1]},e))*{U}')
def reach(H0, L, P, ang):
    t = radians(ang); y, z = P[0]-H0[1], P[1]-H0[2]; q = (H0[1]+y*cos(t)-z*sin(t), H0[2]+y*sin(t)+z*cos(t)); return math.hypot(P[0]-L[0], P[1]-L[1]), math.hypot(q[0]-L[0], q[1]-L[1])
