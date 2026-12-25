"""Rear of the server, drawn facing the viewer from the rear photo and turned round by build.py. The rear face is y = -430 here."""
from common import *
FANR = [(FX(x), FZ(y)) for y in (237, 377, 556) for x in COLS]; PSUX = [181, 314, 446.5, 578, 710, 842]; TRAYZ = -112.7
def rear(FAN):
    c = Comp('REAR', 'Rear panel and fans'); E = 'Rear frame'; c.group(E); G = 'Exhaust grille'; c.group(G, (0, -260, 0), 0, .7); c.group('Exhaust fans', (0, 190, 0), .1, .9); y = YF
    pl = rrect(FX(104), FZ(651), FX(919), FZ(147), 1); H = unary_union([lattice(263, 99, FR(132, 163, 892, 462), 6.4), lattice(556, 88, FR(132, 488, 892, 635), 6.4)]); b = B(); sheet_axis(b, pl.difference(H), y, y+2.4, 'shell'); [b.box(*sorted((s*213, s*211.6)), y+2.4, y+14, FZ(650), FZ(148), 'shell') for s in (-1, 1)]; c.part(G, 'Exhaust panel', b, .3, 'The hexagons of the front, repeated in black. Hot air leaves here.')
    b = B(); [hexmesh(b, q, 5.1, y+3.4, 'fanblk', .44) for q in (FR(130, 161, 894, 464), FR(130, 486, 894, 637))]; c.part(G, 'Fine mesh', b, 0, 'A finer mesh behind the panel.'); b = B(); [recess_screw(b, FX(p), y, FZ(q), 1.9) for p in (112, 911) for q in (156, 300, 475, 642)]; c.part(G, 'Panel screws', b, 0, recalc=True)
    for i, (x, z) in enumerate(FANR): embed(c, 'Exhaust fans', FAN, ('Front blades', 'Front hub', 'Fan housing', 'Front motor coils', 'Rear hub', 'Rear blades', 'Blind-mate connector'), Matrix.Translation((x, y-4, z)), f'Exhaust fan {i+1}')
    op = [rect(-211.5, TRAYZ-41.8, 212.6-.4, TRAYZ+41.8)]+[rect(FX(px)-w/2, FZ(py)-h/2, FX(px)+w/2, FZ(py)+h/2) for (px, py), w, h in [((p, 862), 66, 58.6) for p in PSUX]]
    b = B(); sheet_axis(b, rect(-214, -221, 214, FZ(651.5)).difference(unary_union(op)), y+1.2, y+3.2, 'shell'); sheet_axis(b, rect(-214, FZ(651.5), 214, 221).difference(rect(-206, FZ(645), 206, 214)), y+4, y+6, 'shell'); [b.box(-214, 214, y+1.2, y+18, *q, 'shell') for q in ((219.6, 221), (-221, -219.6), (FZ(804.5)-.6, FZ(804.5)+.6), (FZ(652)-.6, FZ(652)+.6))]; [b.box(*sorted((s*214, s*212.6)), y+1.2, y+18, -221, 221, 'shell') for s in (-1, 1)]; c.part(E, 'Rear frame', b, .15, 'Openings for the motherboard tray and six power supplies.')
    return c
