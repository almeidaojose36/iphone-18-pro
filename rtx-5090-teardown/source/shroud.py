from common import *
def shroud():
    c = Comp('SHROUD', 'Front shroud'); c.group('Shroud', (0, -30, 0), .1, 1); c.group('Light bar', (0, 0, 55), .1, .9); c.group('Turquoise inlay', (0, -75, 0), .0, .8); c.group('Fan 3 surround', (0, -52, 0), .1, .9)
    for q in c.groups: c.groups[q]['shell'] = 1
    F0, F1 = -36.2, -19.; holes = unary_union([circ(x, 0, r, 120) for x, r in zip(FANS, (57.4, 57.4, 59.5))]); right = rect(168, -90, 200, 90); left = rect(-200, -90, -165.5, 90)
    b = B(); fr = OUT.difference(INN).union(TQ.buffer(.4, join_style=2)).difference(circ(FANS[2], 0, 59.2, 120)); b.prism(fr, F0, F1, 'au')
    b.prism(OUT.intersection(left), F1, -9.3, 'au'); b.prism(OUT.intersection(right), F1, -8.7, 'au'); b.prism(OUT.intersection(right).difference(rect(100, -58.9, 200, 58.8)), -8.7, 16.4, 'au'); b.prism(OUT.intersection(left), 14.8, 28, 'au')
    c.part('Shroud', 'Shroud frame', b, .9, 'One rigid metal frame. It guides air from the fans into the fins and carries the turquoise.')
    b = B()
    for s in (-1, 1):
        for z0, z1, d in ((49.5, 53, 1.5), (53.8, 58, 0), (58.8, 62.5, 1)): b.box(-176+d, -167, -9.4, 14.9, *sorted((s*z0, s*z1)), 'au')
    c.part('Shroud', 'End crossbars', b, .4, 'Tie the front and rear halves of the shroud together at the bracket end.')
    pan = Fg([(108,369),(640,369),(672,402),(692,425),(705,440),(700,560),(706,600),(760,650),(108,650),(98,640),(98,380)]).difference(holes); b = B(); b.prism(pan, -31.2, -28.6, 'au'); c.part('Shroud', 'Fan panel', b, .7, 'Recessed panel around the fans.')
    b = B(); b.prism(Fg([(98,648),(935,648),(945,662),(98,664)]), -26, -24, 'au'); b.prism(hexes(Fg([(98,350),(598,350),(612,371),(98,371)]), 2.1, .82), -26, -25.2, 'aud'); b.prism(Fg([(98,350),(598,350),(612,371),(98,371)]), -24.6, -24.2, 'black')
    for x in (245, 425): b.prism(Fg([(x,352),(x+38,352),(x+50,370),(x+20,370)]), -30.5, -25, 'au')
    c.part('Shroud', 'Edge vents', b, .15, 'Honeycomb slots along the long edges let extra air in.')
    b = B()
    for x in FANS[:2]: b.lathe([(FR, -18), (FR, -34.6), (FR+.7, -35.6), (55, -35.6), (56.6, -34.2), (57.7, -31.4), (57.7, -28.6), (54.6, -28.6), (54.6, -18), (FR, -18)], 'aup', (x, 0, 0), 120)
    c.part('Shroud', 'Fan surrounds', b, 0, 'Smooth lips feed air to the blades without turbulence.', recalc=True)
    # panel engraving, plaque and light grooves
    e = []; q = lambda p, w=.7: e.append(Fg(stroke(p, w)))
    for X in (113,): q(crop(60,325,3,[(180,262),(152,300),(152,190),(180,163),(275,163),(296,182)])); q(crop(60,325,3,[(152,805),(152,915),(180,942),(270,942),(292,925)]))
    q(crop(60,325,3,[(905,257),(1090,257)])); q(crop(60,325,3,[(880,890),(1115,890)])); q(crop(520,325,3,[(320,257),(400,257)])); q(crop(520,325,3,[(300,890),(420,890)]))
    for x, r, a0, a1 in ((FANS[0], 67, -48, -14), (FANS[0], 67, 14, 47), (FANS[1], 67, -47, -36), (FANS[1], 67, 36, 44)): e.append(sector(x, 0, r-.14, r+.14, a0, a1, 24))
    pl = Fg(crop(60,325,3,[(863,163),(1062,163),(1100,203),(900,203)])); e += [outline(pl, .3), Fg(text('ASUS', 60+970/3, 325+184/3, 7, 'Inter-BlackItalic', 30, 'm'))]
    b = B(); b.prism(unary_union(e).intersection(pan), -31.2, -31.34, 'etch'); c.part('Shroud', 'Panel engraving', b, 0)
    # lettering on the long edge
    b = B(); zt = 67.93; b.prism(Tg(unary_union([logo(126, 599, 49), text('GEFORCE RTX', 160, 599, 25, 'Inter-Bold', 243), text('TM', 405, 589, 3, 'Inter-Bold', 7)])), zt, zt+.16, 'etch', 'z'); c.part('Shroud', 'GEFORCE RTX lettering', b, 0, 'Reads the right way up when the card is seen from above.')
    # honeycomb side vents at the bracket end
    b = B(); X = -178.8; slot = Lg([(598,128),(637,128),(637,743),(598,743)]); W = [[(600,y+34),(635,y),(635,y+42),(600,y+76)] for y in (155, 208, 262)]+[[(600,y),(635,y+34),(635,y+76),(600,y+42)] for y in (546, 598, 648)]
    wins = unary_union([Lg(w) for w in W]); b.prism(outline(slot, .5), X, X-.35, 'aup', 'x'); b.prism(slot.difference(wins), X, X-.12, 'aub', 'x'); b.prism(wins, X, X-.05, 'black', 'x'); b.prism(hexes(wins, 1.6, .7), X, X-.3, 'au', 'x'); c.part('Shroud', 'Side vents', b, 0, 'Honeycomb openings beside the bracket.')
    b = B(); X = 178.8; L = [[(462,858),(462,790),(432,765),(432,600),(460,570),(460,510),(445,510),(445,490),(432,490),(432,425),(476,380)], [(437,470),(476,415)], [(437,455),(476,400)], [(448,585),(448,512)]]; b.prism(unary_union([Rg(stroke(p, 1.6)) for p in L]).intersection(rect(-38, -60, -8.9, 60)), X, X+.14, 'etch', 'x'); c.part('Shroud', 'End engraving', b, 0)
    # inlay
    t = TQ.difference(circ(FANS[2], 0, 61.4, 120)); b = B(); b.prism(t.buffer(-.9, join_style=2), F0+.2, F0-.35, 'tq'); top = Tg([(540,572.6),(953,572.6),(953,588),(560,588)]); b.prism(top.buffer(-.7, join_style=2), zt-.2, zt+.3, 'tqt', 'z'); c.part('Turquoise inlay', 'Turquoise panels', b, .12, 'The turquoise wraps from the fan side over the long edge.')
    b = B(); b.prism(outline(t, .9), F0+.2, F0-.75, 'aup'); b.prism(outline(top, .7), zt-.2, zt+.6, 'aup', 'z'); c.part('Turquoise inlay', 'Gold borders', b, .1, 'Polished edges hold each piece of turquoise.')
    b = B(); ring(b, FANS[2], -34.6); c.part('Fan 3 surround', 'Turquoise fan ring', b, 0, 'The third fan is framed by a graduated turquoise and gold ring.', recalc=True)
    b = B(); b.box(-160, 166, -17.2, -9, 56, 57.2, 'aud'); b.box(-160, 166, -17.2, -16.4, 56, 63, 'aub'); b.box(-160, 166, -9.8, -9, 56, 63, 'aub'); c.part('Light bar', 'Light bar housing', b, .2, 'Channel for the lighting strip along the upper edge.'); b = B(); b.box(-158.5, 164.5, -16.3, -9.9, 57.2, 62.4, 'bar'); c.part('Light bar', 'Light bar diffuser', b, .5, 'Spreads the light of the LEDs below it into one even line.')
    b = B(); b.box(-158, 164, -14.6, -11.6, 56.2, 56.9, 'pcbk')
    return c
