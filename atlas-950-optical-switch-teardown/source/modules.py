"""Vertical fan module and power shelf: both are repeated in the cabinet as linked copies."""
from shared import *
FZ = (-228, -80, 80, 228)
def fanmod():
    """84 x 620 x 110 mm, fans face the front"""
    c = Comp('FANS', 'Vertical fan module'); F, N, H, E_ = 'Front bezel', 'Fans', 'Housing', 'Control unit'; c.group(F, (0, -170, 0), 0, .8); c.group(N, (0, -70, 0), .1, .9); c.group(H); c.group(E_, (0, 130, 0), .1, 1)
    fz = (-205, -112, 80, 173)
    b = B(); hole = unary_union([circ(0, z, 37.5, 48) for z in fz]); [b.prism(rrect(-42, a, 42, e, 2).difference(hole), -55, -52, 'gun') for a, e in ((-310, -18), (-16, 310))]; c.part(F, 'Bezel', b, .5, 'Two units of two fans, one above the other.')
    b = B(); [guard(b, 0, -56.4, z, 36, 5) for z in fz]; [screw(b, s*36.5, -55, z+o, 2.2, 'steel') for z in fz for s in (-1, 1) for o in (-36, 36)]; c.part(F, 'Wire guards', b, 0, 'Let air through and keep fingers and fibres out.', recalc=True)
    b = B()
    for z in (232, -258): b.prism(rrect(-40, -92, 40, -55, 6).difference(rrect(-32, -84, 32, -50, 4)), z-3, z+3, 'black_metal', 'z')
    for z in (-158, 126): b.prism(rrect(-82, z-26, -55, z+26, 6).difference(rrect(-76, z-20, -50, z+20, 4)), -41, -36.5, 'black_metal', 'x')
    c.part(F, 'Pull handles', b, .8, 'Pull a unit straight out to change it.')
    b = B(); [b.cyl((x, -55, z), 2.4, -.8, m, 'y', 16) for x, z, m in ((8, 290, 'ledg'), (18, 290, 'ledy'), (8, 278, 'ledg'), (18, 278, 'ledy'), (12, -290, 'ledg'))]; b.cyl((-20, -55, 284), 5, -3, 'black_metal', 'y', 24); b.prism(rrect(-32, -300, -12, -278, 2), -55, -56, 'black'); c.part(F, 'Status lights and switch', b, .1, 'Show at a glance which fan needs changing.')
    for i, z in enumerate(fz): b = B(); rotor(b, 0, -30, z, 36, 26, 7, 7, 5, .4); o = c.part(N, f'Fan {i+1}', b, 0, 'Each fan has its own motor, so one failure does not stop the air.', origin=(0, -30, z), recalc=True); o['spin'] = 1
    b = B(); [b.prism(rrect(-40, z-41, 40, z+41, 3).difference(circ(0, z, 37.5, 48)), -50, -12, 'black') for z in fz]; [b.box(-2.5, 2.5, -13, -11, z-39, z+39, 'black') for z in fz]; [b.box(-39, 39, -13, -11, z-2.5, z+2.5, 'black') for z in fz]; c.part(N, 'Fan frames', b, .5, 'Tight frames stop air leaking back around the blades.')
    b = B(); pl = rect(-50, -309, 52, 309); [b.prism(pl, *sorted((s*42, s*40.8)), 'alu', 'x') for s in (-1, 1)]; [b.box(-40.8, 40.8, -50, 52, *sorted((s*309, s*307.8)), 'alu') for s in (-1, 1)]; b.box(-40.8, 40.8, -50, 52, -17.6, -16.4, 'alu'); c.part(H, 'Housing', b, .3, 'A plain metal duct.')
    b = B(); [screw(b, s*42, y, z, 2.2, 'gunscrew', 'x', s) for s in (-1, 1) for y in (-40, 42) for z in np.linspace(-290, 290, 7)]; honey(b, -40, 40, -307, 307, 9, 51, 52, 'gund', .44); c.part(H, 'Rear mesh and screws', b, 0)
    b = B(); b.box(-32, 32, 20, 21.6, 200, 300, 'pcbk'); [b.box(x-6, x+6, 18, 20, z-6, z+6, 'chip') for x, z in ((-16, 280), (14, 262))]; [smd(b, -24+i*6, 240+j*5, 1.4, .8, 18.8, 20, 'ceramic') for i in range(9) for j in range(2)]; [can(b, -20+i*13, 220, 20, 5, 14) for i in range(4)]; b.box(-22, 22, 21.6, 34, 204, 216, 'slot'); c.part(E_, 'Fan controller', b, .1, 'Sets fan speed from the temperature. Illustrative.', recalc=False)
    return c
def shelf():
    """440 x 43.5 x 365 mm. Four plug-in power units facing the front, copper links at the sides"""
    c = Comp('POWER', 'Power shelf'); L, PU, T, K = 'Shelf cover', 'Power units', 'Shelf', 'Copper links'; c.group(L, (0, 0, 260), 0, .8, rot=FLAT); c.groups[L]['shell'] = 1; c.group(PU, (0, -300, 0), .1, 1); O = 'Open power unit'; c.group(O, (0, -300, 0), .1, 1); OC = 'Unit cover'; c.group(OC, (0, -300, 130), .1, 1); c.group(T); c.group(K, (0, 0, 0))
    hw, hh, y0, y1 = 220, 21.7, -182, 182
    b = B(); b.prism(rect(-hw, y0+4, hw, y1), -hh, -hh+1.2, 'alu'); [b.box(*sorted((s*hw, s*(hw-1.2))), -hh+1.2, -hh+7, y0+4, y1, 'alu') for s in (-1, 1)]; c.part(L, 'Cover', b, .3, 'Closes the shelf so air is forced through the power units.')
    b = B(); [flatscrew(b, x, -hh, z, 2.3, 'lidscrew') for x in (-200, -100, 0, 100, 200) for z in (-165, 0, 168)]; c.part(L, 'Cover screws', b, 0, recalc=True)
    b = B(); b.box(-hw, hw, y0+4, y1, -hh, -hh+1.2, 'alu'); [b.box(*sorted((s*hw, s*(hw-1.2))), y0+4, y1, -hh+1.2, hh-1.4, 'alu') for s in (-1, 1)]; [b.box(x-.6, x+.6, y0+20, y1-30, -hh+1.2, hh-2, 'grey') for x in (-110, 0, 110)]; b.box(-hw+1.2, hw-1.2, y1-1.2, y1, -hh+1.2, hh-1.4, 'alu'); c.part(T, 'Shelf', b, .3, 'Holds four units side by side.')
    b, k = B(), B(); b.box(-210, 210, y1-34, y1-28, 2, 16, 'cumill2'); b.box(-210, 210, y1-22, y1-16, -16, -2, 'cumill2'); [k.box(x-14, x+14, y1-46, y1-34, -14, 14, 'black') for x in (-165, -55, 55, 165)]; c.part(T, 'Collector bars', b, .5, 'Copper bars add up the current of all four units.'); c.part(T, 'Unit sockets', k, .5, 'Units plug in blind from the front.')
    b, k = B(), B()
    for s in (-1, 1):
        b.box(*sorted((s*hw, s*(hw+44))), 60, 150, -9, 9, 'cumill2'); k.box(*sorted((s*(hw+40), s*(hw+43.9))), 40, 170, -19, 19, 'black_metal'); [ringlathe(k, [(.01, 0), (6, 0), (6, 4), (.01, 4)], 'brass', (s*(hw+44), y, 0), s, 6, 'x') for y in (52, 105, 158)]
    c.part(K, 'Copper side links', b, 1, 'Thick copper carries low-voltage, high-current power out of the shelf.'); c.part(K, 'Link brackets', k, .4, 'Bolt the links to the cabinet wiring.', recalc=True)
    for i, xc in enumerate((-165, -55, 55, 165)):
        op = i == 3; g = O if op else PU; u = f'Unit {i+1} '; w = 53; b, k, f = B(), B(), B(); fx, ix = xc-22, xc+20
        b.prism(rrect(xc-w, -20.4, xc+w, 20.4, 1).difference(circ(fx, 0, 17.6, 36)).difference(rect(ix-13, -13, ix+13, 13)), y0, y0+2, 'cagef'); guard(k, fx, y0-1.4, 0, 16.6, 4, 'steel', .5); [screw(k, fx+a*16.6, y0, e*16.6, 1.6, 'steel') for a in (-1, 1) for e in (-1, 1)]
        k.prism(rect(ix-13, -13, ix+13, 13).difference(rrect(ix-10, -8, ix+10, 8, 3)), y0-1.5, y0+4, 'black'); k.box(ix-13, ix+13, y0+16, y0+17, -13, 13, 'black'); [k.box(ix+a-1, ix+a+1, y0+4, y0+16, e-2.4, e+2.4, 'steel') for a, e in ((-6, -2), (6, -2), (0, 3))]
        k.box(xc+37, xc+44, y0-9, y0, -13, -7, 'orange'); k.box(xc+37, xc+44, y0-12, y0-8, -18, -7, 'orange'); [k.cyl((xc+46, y0, z), 1.3, -.5, m, 'y', 12) for z, m in ((14, 'ledg'), (9, 'ledy'))]; k.prism(rrect(xc-49, y0-26, xc-43, y0, 2), -13, 13, 'black_metal', 'z')
        rotor(f, fx, y0+16, 0, 16.6, 16)
        cs = B(); cs.box(xc-w, xc+w, y0+2, y1-50, -20.4, -19.4, 'grey'); [cs.box(*sorted((xc+s*w, xc+s*(w-1))), y0+2, y1-50, -19.4, 19.4, 'grey') for s in (-1, 1)]; cv = B(); cv.box(xc-w, xc+w, y0+2, y1-50, 19.4, 20.4, 'grey')
        if op: c.part(OC, 'Unit 4 cover', cv, .2, 'Removed to show the inside.')
        else: cs.join(cv); cs.box(xc-w+1, xc+w-1, y1-51, y1-50, -19.4, 19.4, 'grey')
        c.part(g, u+'case', cs, .2, 'One of four identical units that share the load.'); c.part(g, u+'face', b, .2); c.part(g, u+'inlet, guard and latch', k, .1, 'Mains goes in here. The orange latch releases the unit.'); c.part(g, u+'fan', f, 0, recalc=True)
        if not op: continue
        # inside of unit 4, illustrative: a flat board, parts standing up
        b = B(); b.box(xc-50, xc+50, y0+28, y1-48, -16.5, -15, 'fr4g'); b.box(xc-12, xc+12, y1-48, y1-30, -16.5, -15, 'fr4g'); [b.box(xc-11+j*3, xc-9+j*3, y1-46, y1-31, -15, -14.9, 'gold') for j in range(8)]; c.part(g, 'Unit 4 board', b, .1, 'Turns mains voltage into low-voltage direct current. Inside layout is illustrative.')
        up = lambda e, x, y: Matrix.Translation((x, y, -15)) @ Matrix.Rotation(-pi/2, 4, 'X'); b = B()
        for x, y in ((xc-32, y0+60), (xc-32, y0+88), (xc-4, y0+60), (xc-4, y0+88)): e = B(); can(e, 0, 0, 0, 12.5, 31); b.join(e, up(e, x, y))
        for i_ in range(6): e = B(); can(e, 0, 0, 0, 4.6, 16); b.join(e, up(e, xc-38+i_*15, y1-62))
        c.part(g, 'Unit 4 capacitors', b, 0, 'Bridge the gaps between mains cycles.', recalc=True)
        b = B(); toroid(b, Matrix.Translation((xc+30, y0+70, -13)) @ Matrix.Rotation(pi/2, 4, 'X'), 7, 15, 14, 22, 1.2, 'coregreen'); c.part(g, 'Unit 4 filter coil', b, 0, 'Keeps electrical noise off the mains.', recalc=True)
        b = B()
        for x in (xc-24, xc+24): b.box(x-16, x+16, y0+176, y0+206, -14.5, -8, 'ferrite'); b.box(x-16, x+16, y0+176, y0+206, 8, 14, 'ferrite'); [b.box(x+a-3, x+a+3, y0+176, y0+206, -8, 8, 'ferrite') for a in (-13, 13)]; b.box(x-9.4, x+9.4, y0+172, y0+210, -7.6, 7.6, 'tape')
        c.part(g, 'Unit 4 transformers', b, .5, 'Step the voltage down.')
        b = B(); [(b.box(xc+x-2, xc+x+2, y0+112, y0+164, -14, 17, 'alu'), [b.box(xc+x-10, xc+x+10, y0+113+j*5, y0+114.2+j*5, -6, 17, 'fin') for j in range(11)]) for x in (-30, 0, 30)]; c.part(g, 'Unit 4 heatsinks', b, 0, 'Cool the switching transistors.')
    return c
