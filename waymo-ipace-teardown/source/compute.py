"""Self-driving computers in the boot: aluminium boxes, braided coolant hoses and orange cables as in the boot photo. Boards inside are illustrative."""
from common import *; from sensors import board
ZF_ = 652.
def box(b, x0, x1, y0, y1, z0, z1, m='casing', fins=True):
    q = rrect(x0, y0, x1, y1, 10, 4); b.prism(outline(q, 6), z0, z1, m, 'z'); b.prism(q, z0-6, z0, m, 'z')
    if fins: [b.box(x, x+4, y1, y1+16, z0+6, z0+44, m) for x in np.arange(x0+8, x1-10, 11)]
    [b.box(*sorted((xx, xx+s_*26)), y-24, y+24, z0-6, z0+2, m) or b.cyl((xx+s_*15, y, z0+2), 7, 6, 'steel', 'z', 6) for xx, s_ in ((x0, -1), (x1, 1)) for y in (y0+60, y1-60)]
def lid(b, x0, x1, y0, y1, z, m='casing', fins=False):
    q = rrect(x0, y0, x1, y1, 10, 4); b.prism(q, z, z+6, m, 'z'); [b.cyl((*q.buffer(-10).exterior.interpolate(t, True).coords[0], z+6), 5, 3, 'steel', 'z', 6) for t in np.arange(12)/12]
    if fins: [b.prism(rrect(x, y0+30, x+5, y1-26, 2, 2), z+6, z+26, m, 'z') for x in np.arange(x0+22, x1-24, 13)]
    else: b.prism(rrect(x0+34, y0+40, x1-34, y1-40, 12, 4), z+6, z+9, m, 'z')
def fitting(b, x, y, z, r=17):
    rod(b, (x, y, z), (x, y+14, z), r*1.25, 'nickel', 6); rod(b, (x, y+14, z), (x, y+44, z), r, 'nickel', 28); rod(b, (x, y+44, z), (x, y+58, z), r*1.2, 'nickel', 28)
def compute():
    c = Comp('COMPUTE', 'Boot computers'); G = c.group; G('Main computer case'); G('Main computer boards', (0, 0, 330), .15, .8); G('Main computer lid', (0, 0, 620), 0, .7); G('Second computer case'); G('Second computer boards', (0, 0, 330), .15, .8); G('Second computer lid', (0, 0, 620), 0, .7); G('Finned power unit', (-380, 0, 60), .1, .8); G('Coolant hoses', (0, 420, 120), .1, .8); G('Cables', (0, -420, 260), .1, .8)
    A, Q = (36, 350, 1570, 1930), (-300, 10, 1580, 1950); z0 = ZF_+6
    b = B(); box(b, *A, z0, z0+214); b.prism(rrect(70, z0+70, 320, z0+190, 8, 4), 1930, 1933, 'casing'); c.part('Main computer case', 'Main computer case', b, .8, 'Milled aluminium box, about the size of a suitcase.'); b = B(); lid(b, *A, z0+214); c.part('Main computer lid', 'Main computer lid', b, .6, 'Plain lid, as in the boot photo.')
    b = B(); box(b, *Q, z0, z0+190); y1 = Q[3]; b.prism(rrect(-286, z0+64, -4, z0+176, 8, 4), y1, y1+6, 'casing')
    for i, x in enumerate((-262, -222, -182)): ringlathe(b, [(.01, 0), (15, 0), (15, 12), (12, 13), (12, 5), (.01, 5)], 'nickel', (x, y1+6, z0+150), 1, 24)
    for x in (-262, -230): b.prism(rrect(x-12, z0+84, x+12, z0+108, 4, 3), y1+6, y1+22, 'trimdk'); rod(b, (x, y1+22, z0+96), (x, y1+36, z0+96), 9, 'hv')
    [fitting(b, x, y1+6, z0+z) for x, z in ((-140, 140), (-90, 140), (-40, 140), (-40, 96))]; [b.cyl((x, y1+6, z), 4.5, 3, 'steel', 'y', 6) for x in (-276, -14) for z in (z0+72, z0+168)]; c.part('Second computer case', 'Second computer case', b, .7, 'Coolant, power and data plugs face the tailgate.', recalc=False); b = B(); lid(b, *Q, z0+190, fins=True); c.part('Second computer lid', 'Finned lid', b, .4, 'Fins help shed heat.')
    for k, (nm, R_, gz, tx) in enumerate((('Main computer', A, 'Main computer boards', 'DRIVE COMPUTER A'), ('Second computer', Q, 'Second computer boards', 'DRIVE COMPUTER B'))):
        cx, cy, w, h = (R_[0]+R_[1])/2, (R_[2]+R_[3])/2, R_[1]-R_[0]-34, R_[3]-R_[2]-34; b = B(); b.prism(rrect(R_[0]+12, R_[2]+12, R_[1]-12, R_[3]-12, 6, 3), z0+34, z0+40, 'alu', 'z'); P = []; xs = np.linspace(R_[0]+44, R_[1]-44, 6)
        for i, x in enumerate(xs): P += [(x, R_[2]+44, z0+47), (x, R_[3]-44, z0+47)][::1 if i % 2 == 0 else -1]
        sweep(b, P, [(8*cos(a), 6*sin(a)) for a in np.arange(10)*pi/5], 'copper'); c.part(gz, nm+' cold plate', b, .4, 'Coolant runs through copper pipes under the chips. '+ILL)
        board(c, gz, nm+' board', cx, cy, z0+66, w, h, 40+k, None, 'Works out what the sensors see and how to drive. '+ILL, tx); b = B()
        for i, (dx, dy) in enumerate(((-.24, .2), (.24, .2), (-.24, -.2), (.24, -.2))): x, y = cx+dx*w, cy+dy*h; b.prism(rrect(x-34, y-34, x+34, y+34, 4, 3), z0+76, z0+82, 'satin', 'z'); [b.box(x-32, x+32, y-32+j*8, y-29+j*8, z0+82, z0+108, 'alu') for j in range(8)]
        c.part(gz, nm+' heat sinks', b, .4, 'Four processors sit below these. '+ILL)
    b = B(); X = (-500, -345, 1610, 1900); q = rrect(X[0], X[2], X[1], X[3], 8, 3); b.prism(q, z0-6, z0+150, 'body2', 'z'); [b.box(X[0]+6, X[1]-6, y, y+5, z0+150, z0+186, 'casing') for y in np.arange(X[2]+8, X[3]-8, 13)]; [b.box(x, x+4, X[3], X[3]+18, z0, z0+140, 'casing') for x in np.arange(X[0]+8, X[1]-8, 13)]; [b.cyl((x, X[3]+4, z0+z), 11, 16, 'trimdk', 'y', 24) for x in (-470, -430, -390) for z in (60, 100)] ; c.part('Finned power unit', 'Power unit', b, .6, 'Turns battery power into the lower voltages the computers need. '+ILL)
    sec = [(12.5*cos(a), 12.5*sin(a)) for a in np.arange(14)*2*pi/14]
    H_ = [[(-140, y1+58, z0+140), (-140, y1+110, z0+138), (-60, y1+150, z0+60), (120, y1+150, z0+22), (330, y1+130, z0+70), (450, y1+70, z0+150), (536, y1-20, z0+190)], [(-90, y1+58, z0+140), (-88, y1+100, z0+138), (0, y1+140, z0+84), (180, y1+138, z0+50), (340, y1+108, z0+90), (450, y1+40, z0+128), (536, y1-60, z0+140)], [(-40, y1+58, z0+140), (-34, y1+88, z0+140), (60, y1+100, z0+130), (190, y1+66, z0+130), (200, y1+4, z0+130)]]; b = B(); e = B()
    for P in H_: P = spline(P, 7.); sweep(b, P, sec, 'braid', up=(.12, .06, 1)); [rod(e, P[i], Vector(P[i])+(Vector(P[i+s_])-Vector(P[i])).normalized()*34, 17, 'nickel', 24) for i, s_ in ((0, 1), (len(P)-1, -1))]
    c.part('Coolant hoses', 'Braided coolant hoses', b, 0, 'Steel-braided hoses carry coolant to and from the computers.', recalc=True); [ringlathe(e, [(.01, 0), (26, 0), (26, 8), (18, 10), (.01, 10)], 'nickel', (537, y1+dy, z0+z), -1, 32, 'x') for dy, z in ((-20, 190), (-60, 140))]; c.part('Coolant hoses', 'Hose fittings', e, .4, 'Screwed metal ends.')
    for i, x in enumerate((-262, -230)): c.tube('Cables', f'Computer power cable {i+1}', bent([(x, y1+34, z0+96), (x, y1+70+i*18, z0+96), (-420, y1+80+i*18, z0+70), (-520, y1+20, z0+90+i*26)], 40), 8.5, 'hv', 'High-voltage supply.')
    for i in range(3): c.tube('Cables', f'High-voltage cable {i+1}', bent([(-528, 1960, 800+i*26), (-500+i*12, 1800, 930+i*20), (-440, 1420, 960+i*22), (-200, 1352, 962+i*22), (60, 1346, 964+i*22)], 80), 8.5, 'hv', 'Runs along the back of the seat.')
    b = B()
    for i in range(4): sweep(b, spline([(-180, 1346, 940-i*13), (100, 1350, 944-i*13), (330, 1352, 926-i*13), (500, 1380, 930-i*13), (532, 1500, 930-i*13)], 14), [(5*cos(a), 5*sin(a)) for a in np.arange(8)*pi/4], 'hose')
    for i, x in enumerate((60, 120, 180, 240)): sweep(b, spline([(x, 1572, z0+150), (x, 1530, z0+160), (x+10, 1440, z0+220), (x+30, 1370, 900)], 14), [(4.5*cos(a), 4.5*sin(a)) for a in np.arange(8)*pi/4], 'hose')
    [b.box(x-9, x+9, 1336, 1364, 884, 960, 'trimdk') for x in (-120, 80, 280, 430)]; b.box(-190, -150, 1330, 1366, 890, 950, 'trimdk'); c.part('Cables', 'Sensor data cables', b, 0, 'Carry pictures and distances from the roof and corner sensors.', recalc=True); return c
