"""Floor battery between the axles. Two rows of dark module covers are seen in the exploded photo; the cells inside are illustrative."""
from mech import *
def battery():
    c = Comp('BATTERY', 'Battery pack'); G = c.group; X, Y, Z = 590, 960, 206; NM = 8
    G('Battery case'); G('Cooling plate', (0, 0, 170), .3, .9); G('Battery cells', (0, 0, 380), .2, .85); G('Busbars', (0, 0, 560), .12, .8); G('Module covers', (0, 0, 800), .05, .75); G('Cables', (0, 0, 940), 0, .7)
    b = B(); o = rrect(-X, -Y, X, Y, 26, 5); b.prism(o, Z-8, Z, 'packalu', 'z'); b.prism(outline(o, 12), Z, Z+98, 'packalu', 'z'); b.box(-12, 12, -Y+12, Y-12, Z, Z+84, 'packalu'); [b.box(*sorted((s*12, s*(X-12))), y-3, y+3, Z, Z+80, 'packalu') for s in (-1, 1) for y in np.linspace(-Y+12, Y-12, NM+1)[1:-1]]
    [b.box(*sorted((s*X, s*(X+9))), y-5, y+5, Z-4, Z+90, 'packalu') for s in (-1, 1) for y in np.linspace(-Y+40, Y-40, 17)]; [b.box(x-5, x+5, *sorted((s*Y, s*(Y+9))), Z-4, Z+90, 'packalu') for s in (-1, 1) for x in range(-540, 541, 90)]
    [b.prism(rrect(s*X-(34 if s < 0 else 0), y-36, s*X+(34 if s > 0 else 0), y+36, 8, 4).difference(circ(s*(X+20), y, 7, 16)), Z+30, Z+42, 'nodea', 'z') for s in (-1, 1) for y in (-760, -380, 0, 380, 760)]; c.part('Battery case', 'Battery case', b, 1, 'Aluminium tray that hangs in the middle of the space frame, keeping the weight low.')
    b = B(); [b.prism(rrect(*sorted((s*18, s*(X-16)))[:1], -Y+16, sorted((s*18, s*(X-16)))[1], Y-16, 14, 4), Z+1, Z+6, 'alum', 'z') for s in (-1, 1)]; [b.prism(rrect(x-9, -Y+40, x+9, Y-40, 8, 4), Z+6, Z+9, 'alum', 'z') for x in list(range(-556, -30, 40))+list(range(36, 560, 40))]; [rod(b, (x, -Y-6, Z+20), (x, -Y-50, Z+20), 11, 'alu', 24) for x in (-300, 300)]; c.part('Cooling plate', 'Cooling plate', b, .4, 'Coolant channels carry heat away. Take-off and landing draw the most power. '+ILL)
    t, n, w, w2 = B(), B(), B(), B(); p = 48.; cy = (2*Y-24)/NM; nx = 11; ny = 4
    for s in (-1, 1):
        for j in range(NM):
            y0 = -Y+12+j*cy
            for a in range(nx):
                for d in range(ny):
                    x = s*(12+(X-24)/2+(a-(nx-1)/2)*p); y = y0+cy/2+(d-(ny-1)/2)*p; x += 0; lz(t, [(22.4, Z+10), (22.4, Z+76), (21.6, Z+77), (.01, Z+77)], 'cellwrap', 10, (x, y, 0)); lz(n, [(11, Z+76), (10.5, Z+79.5), (.01, Z+79.5)], 'can', 10, (x, y, 0)); lz(n, [(21.7, Z+77.2), (15, Z+77.6)], 'cellblue', 12, (x, y, 0))
            xm = s*(12+(X-24)/2)
            for d in range(ny):
                y = y0+cy/2+(d-(ny-1)/2)*p; g = unary_union([rect(xm-(nx-1)/2*p-8, y-4, xm+(nx-1)/2*p+8, y+4)]+[circ(xm+(a-(nx-1)/2)*p, y, 11, 14) for a in range(nx)]).difference(unary_union([circ(xm+(a-(nx-1)/2)*p, y, 5, 10) for a in range(nx)])); w.prism(g, Z+80, Z+81.6, 'busbar', 'z')
            w2.box(xm+s*nx*p/2-6, xm+s*nx*p/2+6, y0+22, y0+cy-22, Z+80, Z+85, 'busbar'); w2.box(xm-s*nx*p/2-6, xm-s*nx*p/2+6, y0+22, y0+cy-22, Z+80, Z+85, 'busbar')
    c.part('Battery cells', 'Battery cells', t, 0, f'{2*NM*nx*ny} round cells in {2*NM} modules. Their number and layout are illustrative.', smooth=30, recalc=True); c.part('Battery cells', 'Cell terminals', n, 0, 'Current leaves each cell at the top.'); c.part('Busbars', 'Copper cell links', w, 0, 'Copper strips join the cells of a module. '+ILL); c.part('Busbars', 'Module busbars', w2, .8, 'Thick copper bars link the modules in series. '+ILL)
    b, m = B(), B()
    for s in (-1, 1):
        for j in range(NM):
            y0 = -Y+12+j*cy; x0, x1 = sorted((s*8, s*(X-4))); q = rrect(x0, y0+2, x1, y0+cy-2, 10, 4); b.prism(q, Z+98, Z+106, 'brush_dark', 'z'); b.prism(rrect(x0+10, y0+12, x1-10, y0+cy-12, 8, 4), Z+106, Z+109, 'brush_dark', 'z'); L = q.buffer(-6).exterior; [m.cyl((*L.interpolate(k, True).coords[0], Z+106), 3.4, 3.4, 'steel', 'z', 6) for k in (np.arange(18)+.5)/18]
    c.part('Module covers', 'Module covers', b, .8, 'Sixteen dark lids in two rows, as in the exploded photo.'); c.part('Module covers', 'Cover screws', m, 0, 'Small steel screws round each lid.')
    b, m = B(), B()
    for s in (-1, 1): box_(b, -96, 96, *sorted((s*(Y-150), s*(Y-26))), Z+109, Z+146, 'trimdk', 10); box_(m, -84, 84, *sorted((s*(Y-140), s*(Y-36))), Z+146, Z+150, 'casing', 8); [m.cyl((x, s*(Y-26)-(0 if s > 0 else 0), Z+128), 13, s*22, 'hv', 'y', 24) for x in (-62, -20, 22)]; [m.cyl((x*76, s*(Y-88)+q*44, Z+150), 4, 3, 'steel', 'z', 6) for x in (-1, 1) for q in (-1, 1)]
    c.part('Cables', 'Junction boxes', b, 1.2, 'Switches that cut the battery off from the rest of the car. '+ILL); c.part('Cables', 'High-voltage plugs', m, .7, 'Orange marks high voltage.')
    for i, x in enumerate((-62, -20, 22)): [cable(c, 'Cables', f'Main cable {i+1}, '+('front' if s < 0 else 'rear'), [(x, s*(Y-6), Z+128), (x, s*(Y+60), Z+128), (x*2.2, s*(Y+110), Z+150)], 9, 'hvc', 'Thick copper cable to the inverters.') for s in (-1, 1)]
    return c
