"""Self-driving computers in the boot: an aluminium rack of upright computer blades with blue coolant hoses, as in the exploded photo. Boards inside are illustrative."""
from common import *; from sensors import board
ZF_ = 652.; X0, X1, Y0, Y1, Z0, Z1 = -480., 480., 1372., 1752., 660., 1046.; N_ = 6; ZB = Z0+128.
def compute():
    c = Comp('COMPUTE', 'Boot computers'); G = c.group; G('Rack frame'); G('Computer blades', (0, 0, 520), .1, .75); G('First blade, open', (0, 0, 520), .1, .75); G('Top panels', (0, 0, 800), 0, .65); G('Coolant hoses', (0, 420, 60), .1, .8); G('Cables', (0, -380, 120), .1, .8); G('Power unit', (-420, 0, 40), .1, .8)
    b = B(); t = 26
    for x in (X0, X1-t):
        for y in (Y0, Y1-t): b.box(x, x+t, y, y+t, Z0-6, Z1, 'casing'); [b.box(x-3, x+t+3, y-3, y+t+3, z, z+22, 'body2') for z in (Z0-6, Z1-20)]
    for z in (Z0, Z1-t):
        [b.box(X0+t, X1-t, y, y+t, z, z+t, 'casing') for y in (Y0, Y1-t)]; [b.box(x, x+t, Y0+t, Y1-t, z, z+t, 'casing') for x in (X0, X1-t)]
    b.box(-11, 11, Y0+t, Y1-t, Z1-18, Z1, 'casing'); [b.box(*sorted((x, x+s_*34)), y-20, y+20, Z0-6, Z0+3, 'casing') or b.cyl((x+s_*18, y, Z0+3), 8, 6, 'steel', 'z', 6) for x, s_ in ((X0, -1), (X1, 1)) for y in (Y0+50, Y1-50)]; [b.cyl((x, Y1, z), 5, 4, 'steel', 'y', 6) for x in (X0+13, X1-13) for z in (Z0+40, 850, Z1-34)]; c.part('Rack frame', 'Aluminium rack', b, 1.2, 'Welded frame bolted to the boot floor behind the rear seat.')
    p = (X1-X0-2*t-16)/N_; xs = [X0+t+8+p*(i+.5) for i in range(N_)]; ya, yb, za, zb = Y0+30, Y1-34, Z0+34, Z1-34; f, cs, pl = B(), B(), B()
    for i, x in enumerate(xs):
        hw = p/2-5
        if i: cs.box(x-hw, x+hw-16, ya, yb, za, zb, 'body')
        else: [cs.box(*q, 'body') for q in ((x-hw, x-hw+4, ya, yb, za, zb), (x-hw, x+hw-16, ya, ya+4, za, zb), (x-hw, x+hw-16, yb-4, yb, za, zb), (x-hw, x+hw-16, ya, yb, za, za+4))]
        pl.box(x+hw-16, x+hw, ya, yb+16, za-4, zb+4, 'casing'); [f.box(x-hw+4+j*9, x-hw+7+j*9, yb, yb+22, za+16, zb-70, 'casing') for j in range(int((2*hw-24)/9))]; cs.prism(rrect(x-hw+6, zb-58, x+hw-22, zb-8, 5, 3), yb, yb+5, 'trimdk'); [cs.cyl((x-hw+16+j*16, yb+5, zb-22), 3, 1.5, 'ledb' if 'ledb' in M else 'wblue', 'y', 12) for j in range(3)]
    c.part('Computer blades', 'Computer cases', cs, .8, 'Six upright boxes share the work of driving. The number is read from the exploded photo as closely as it allows.'); c.part('Computer blades', 'Cold plates', pl, .6, 'Coolant flows through the aluminium plate on each box.'); c.part('Computer blades', 'Cooling fins', f, 0, 'Help shed heat towards the tailgate.')
    x = xs[0]; lay = Matrix.Rotation(-pi/2, 4, 'Z'); board(c, 'First blade, open', 'Drive computer board', x+4, (ya+yb)/2, (za+zb)/2, yb-ya-26, zb-za-30, 40, lay, 'Works out what the sensors see and how to drive. '+ILL, 'DRIVE COMPUTER'); b = B()
    for dy, dz in ((-85, 60), (85, 60), (-85, -60), (85, -60)): y, z = (ya+yb)/2+dy, (za+zb)/2+dz; b.prism(rrect(y-34, z-34, y+34, z+34, 4, 3), x-12, x-6, 'satin', 'x'); [b.box(x-36, x-12, y-32+j*8, y-29+j*8, z-32, z+32, 'alu') for j in range(8)]
    c.part('First blade, open', 'Processor heat sinks', b, .4, 'Four processors sit below these. '+ILL)
    b = B(); [(b.prism(outline(rrect(*q, 6, 3), 12), Z1-16, Z1-4, 'casing', 'z'), b.prism(rrect(*q, 6, 3).buffer(-11), Z1-15, Z1-9, 'body', 'z'), [b.box(q[0]+24, q[2]-24, y, y+4, Z1-9, Z1-5, 'trimdk') for y in np.arange(q[1]+26, q[3]-26, 13)]) for q in ((X0+t+2, Y0+t+2, -13, Y1-t-2), (13, Y0+t+2, X1-t-2, Y1-t-2))]; c.part('Top panels', 'Top panels', b, .5, 'Two dark vented lids.')
    # coolant: blue supply rail above, black return below
    sec = lambda r: [(r*cos(a), r*sin(a)) for a in np.arange(14)*2*pi/14]; yr = yb+66; b, e, r_ = B(), B(), B(); rod(b, (X0+40, yr, ZB), (X1-40, yr, ZB), 15, 'alum', 28); rod(b, (X0+40, yr, Z0+42), (X1-40, yr, Z0+42), 15, 'alum', 28); [rod(b, (x, yr, z), (x+s_*10, yr, z), 18, 'nickel', 28) for x, s_ in ((X0+36, 1), (X1-46, 1)) for z in (ZB, Z0+42)]
    for x in xs:
        xx = x+p/2-13; [rod(b, (xx+dx, yb+16, z), (xx+dx, yb+34, z), 11, 'nickel', 6) for dx, z in ((0, zb-30), (-30, za+36))]; sweep(e, spline([(xx, yb+30, zb-30), (xx, yb+52, zb-28), (xx, yb+72, zb-44), (xx, yb+78, zb-80), (xx, yb+74, zb-150), (xx, yr+2, ZB+14)], 8), sec(8.5), 'hoseb', up=(1, 0, 0)); sweep(r_, spline([(xx-30, yb+30, za+36), (xx-30, yb+50, za+36), (xx-30, yb+64, za+28), (xx-30, yr, Z0+54)], 6), sec(8.5), 'hose', up=(1, 0, 0))
    c.part('Coolant hoses', 'Coolant rails and fittings', b, .4, 'Share the coolant between all six boxes.'); c.part('Coolant hoses', 'Blue supply hoses', e, 0, 'Cool liquid goes in here.', recalc=True); c.part('Coolant hoses', 'Black return hoses', r_, 0, 'Warm liquid leaves here.', recalc=True)
    c.tube('Coolant hoses', 'Main supply hose', bent([(X1-36, yr, ZB), (X1+34, yr, ZB), (X1+40, yr-60, ZB-20), (X1+40, yr-200, Z0+16), (X1+30, 1330, Z0+10)], 40), 13, 'hoseb', 'Comes from the cooling system at the front of the car.'); c.tube('Coolant hoses', 'Main return hose', bent([(X1-36, yr, Z0+42), (X1+12, yr, Z0+42), (X1+12, yr-60, Z0+20), (X1+8, 1330, Z0+10)], 30), 13, 'hose')
    # power unit and cables
    b = B(); q = (-566, 1420, -512, 1700); b.prism(rrect(q[0], q[1], q[2], q[3], 6, 3), Z0-4, Z0+190, 'body2', 'z'); [b.box(q[0]+4, q[2]-4, y, y+5, Z0+190, Z0+214, 'casing') for y in np.arange(q[1]+8, q[3]-8, 13)]; c.part('Power unit', 'Power unit', b, .8, 'Turns battery power into the lower voltages the computers need. '+ILL)
    for i in range(2): c.tube('Cables', f'Orange power cable {i+1}', bent([(-540+i*16, 1424, Z0+60), (-540+i*16, 1352, Z0+60), (-300, 1346, Z0+40+i*22), (60, 1346, Z0+24+i*22), (330, 1340, Z0+10+i*22)], 40), 8, 'hv', 'High-voltage supply.')
    b = B()
    for i, x in enumerate(xs): [sweep(b, spline([(x-20+j*14, ya+2, zb-40), (x-20+j*14, ya-18, zb-46), (x-10+j*10, ya-28, 880), (x*.8+j*8, ya-30, 760), (430-i*8, ya-34, 700-j*8)], 16), [(4*cos(a), 4*sin(a)) for a in np.arange(8)*pi/4], 'hoseb' if j == 1 else 'hose') for j in range(3)]
    [b.prism(rrect(x-30, zb-56, x+22, zb-28, 4, 3), ya-6, ya, 'trimdk') for x in xs]; c.part('Cables', 'Sensor data cables', b, 0, 'Carry pictures and distances from the roof and corner sensors.', recalc=True); return c
