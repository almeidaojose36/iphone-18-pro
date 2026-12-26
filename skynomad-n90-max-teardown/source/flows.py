"""Energy streams for the finale: six driving and charging modes, and the Blender timeline that plays them after the take-apart animation."""
from skin import *
BLUE, AMBER, GREEN = (40, 150, 255), (255, 150, 20), (50, 230, 110)
CAR = ('ENGINE', 'POWER', 'BATTERY', 'CHASSIS', 'WHEEL'); MODES = (('ev', CAR), ('cruise', CAR), ('boost', CAR), ('regen', CAR), ('charge', ('CHARGE', 'BATTERY', 'WHEEL')), ('v2l', ('CHARGE', 'BATTERY', 'WHEEL')))
REAR = [(295, -300, 450), (295, 532, 450), (295, 600, 490), (295, 1107, 490), (295, 1107, 640), (280, 1230, 645), (-65, 1330, 640), (-65, 1404, 628), (-65, 1540, 628), (60, 1540, 560), (60, 1560, 420), (60, 1604, 340)]
RL, RR = [(60, 1604, 340), (100, 1604, 330), (800, 1545, 380)], [(60, 1604, 340), (-250, 1604, 330), (-800, 1545, 380)]
LINK = [(300, -1300, 800), (330, -1200, 710), (656, -1120, 500), (656, -960, 345), (300, -950, 352), (300, -860, 440), (295, -300, 450)]            # junction box to battery
FRONT = [(365, -1350, 885), (330, -1410, 700), (-60, -1415, 600), (20, -1415, 590), (60, -1390, 480), (60, -1336, 345)]; FL, FR = [(60, -1336, 345), (190, -1336, 334), (800, -1540, 380)], [(60, -1336, 345), (-250, -1336, 334), (-800, -1540, 380)]
GEN = [(300, -1800, 640), (309, -1798, 850), (309, -1700, 930), (365, -1350, 885)]; FUEL = [(-60, 700, 240), (-60, 300, 236), (-60, -1050, 236), (-170, -1200, 420), (-170, -1560, 780), (-170, -1680, 800)]; CRANK = [(-360, -1800, 460), (300, -1800, 460), (300, -1800, 640)]
PORT = [(900, 1970, 824), (852, 1984, 790), (852, 1984, 694), (790, 1984, 690), (430, 2010, 664), (420, 2160, 630), (300, 2160, 616), (300, 1920, 675), (100, 1920, 675)]; PACK = [(100, 1920, 675), (100, 1725, 640), (376, 1700, 645), (376, 1107, 645), (376, 1107, 488), (376, 575, 488), (420, 535, 472), (400, 300, 480), (200, 0, 450), (0, -500, 450)]; CAMP = [(100, 1920, 675), (40, 2078, 640), (40, 2200, 630), (450, 2300, 660), (450, 2490, 680), (450, 2490, 818), (450, 2560, 818)]
def flows(P):
    rv = lambda q: q[::-1]
    for no, (k, L) in enumerate({
        'ev': [(REAR, BLUE, 20, 1), (RL, BLUE, 20, 1), (RR, BLUE, 20, 1)],
        'cruise': [(FUEL, AMBER, 16, .8), (CRANK, AMBER, 28, 1), (GEN, BLUE, 20, 1), (LINK, BLUE, 20, 1), (FRONT, BLUE, 20, 1), (FL, BLUE, 18, 1), (FR, BLUE, 18, 1), (REAR, BLUE, 20, 1), (RL, BLUE, 20, 1), (RR, BLUE, 20, 1)],
        'boost': [(FUEL, AMBER, 20, 1.6), (CRANK, AMBER, 36, 2), (GEN, BLUE, 28, 2), (rv(LINK), BLUE, 28, 2), (FRONT, BLUE, 28, 2), (FL, BLUE, 26, 2), (FR, BLUE, 26, 2), (REAR, BLUE, 30, 2), (RL, BLUE, 30, 2), (RR, BLUE, 30, 2)],
        'regen': [(rv(REAR), GREEN, 20, 1), (rv(RL), GREEN, 20, 1), (rv(RR), GREEN, 20, 1), (rv(FRONT), GREEN, 18, 1), (rv(FL), GREEN, 18, 1), (rv(FR), GREEN, 18, 1), (LINK, GREEN, 18, 1)],
        'charge': [(PORT, BLUE, 18, 1), (PACK, BLUE, 18, 1)], 'v2l': [(rv(PACK), AMBER, 18, 1), (CAMP, AMBER, 18, 1)]}.items()):
        assert k == MODES[no][0]; [stream(P, k, no+1, q, c, r*1.35, s) for q, c, r, s in L]
def owner(o):
    while o.parent and 'asm' not in o: o = o.parent
    return o
def finish(P, wire_from):
    """sliders for see-through, x-ray, wireframe and energy flow; the scenes for them follow the take-apart animation"""
    ct = P.ctrl; ct['flow'] = 0; ct.id_properties_ui('flow').update(min=0, max=6, description='Energy flow: 0 off, 1 pure electric, 2 motorway cruise, 3 full power, 4 braking, 5 charging, 6 V2L'); ct['flow_time'] = 0.; ct['wheel_angle'] = 0.
    for k, d in (('see_through', '1 = body turns to glass'), ('xray', '1 = everything except the drive system turns to glass'), ('wireframe', '1 = body shown as a wire mesh')): ct[k] = 0.; ct.id_properties_ui(k).update(min=0., max=1., soft_min=0., soft_max=1., description=d)
    flows(P); fadeable(); drive_ = set(CAR)|{'CHARGE'}; dep = []
    for o in P.PC.objects:
        if o.type != 'MESH' or 'part' not in o: continue
        a = owner(o)
        if 'spin' in o: ax = o.get('axis') == 'x'; driven(o, 'rotation_euler', 0 if ax else 1, ct, f"w*{o['spin']*(-1 if a.matrix_basis.to_3x3()[0][0] < 0 else 1):.4f}", w='wheel_angle')
        if a.get('shell') or a['comp'] in ('LID', 'TENT'): driven(o, 'color', 3, ct, ('(1-.92*max(s,x))*(1-w)' if a.get('shell') else '1-.92*x'), s='see_through', x='xray', w='wireframe')
        elif a['comp'] not in drive_: driven(o, 'color', 3, ct, '1-x', x='xray')
    b = bpy.data.materials.new('Wireframe'); nt = b.node_tree
    if nt is None: b.use_nodes = True; nt = b.node_tree
    nt.nodes.clear(); e, u = nt.nodes.new('ShaderNodeEmission'), nt.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value = (.45, .78, 1, 1); e.inputs[1].default_value = 1.6; nt.links.new(e.outputs[0], u.inputs[0])
    bpy.context.window.scene = P.PC; P.PC.view_layers[0].update(); cu = bpy.data.curves.new('Wire body', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .17; cu.bevel_resolution = 0; cu.materials.append(b)
    from shapely.ops import linemerge
    for o in P.PC.objects:                                    # contour lines: every outer panel cut at regular heights, lengths and widths
        if o.type != 'MESH' or o.get('label') not in wire_from or not (owner(o).get('shell') or owner(o)['comp'] == 'LID'): continue
        me = o.data; me.calc_loop_triangles(); v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); W = np.array(o.matrix_world); v = v.reshape(-1, 3) @ W[:3, :3].T+W[:3, 3]; t = np.empty(len(me.loop_triangles)*3, int); me.loop_triangles.foreach_get('vertices', t); t = v[t.reshape(-1, 3)]
        n = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]); n /= np.linalg.norm(n, axis=1, keepdims=True)+1e-12; mid = t.mean(1); out = np.c_[mid[:, 0], np.clip(mid[:, 1], -190, 200)*-1+mid[:, 1], mid[:, 2]-80]; keep = (n*out).sum(1) > 0
        t, n = t[keep], n[keep]
        for ax, step in ((1, 11.), (2, 9.), (0, 13.)):
            sel = np.abs(n[:, ax]) < (.75 if ax else .55); q = t[sel]; a = [k for k in range(3) if k != ax]
            if not len(q): continue
            for h in np.arange(math.ceil(q[..., ax].min()/step)*step, q[..., ax].max(), step):
                d = q[..., ax]-h; m = (d.min(1) < 0) & (d.max(1) > 0); r_, d = q[m], d[m]; L = []
                for k in range(len(r_)):
                    p = [r_[k, x]+(r_[k, y]-r_[k, x])*d[k, x]/(d[k, x]-d[k, y]) for x, y in ((0, 1), (1, 2), (2, 0)) if d[k, x]*d[k, y] < 0]
                    if len(p) == 2: g = [tuple(np.round(z[a], 2)) for z in p]; g[0] != g[1] and L.append(g)
                if not L: continue
                g = linemerge(L) if len(L) > 1 else LineString(L[0])
                for ln in getattr(g, 'geoms', [g]):
                    if ln.length < 4: continue
                    c = list(ln.simplify(.25).coords); sp = cu.splines.new('POLY'); sp.points.add(len(c)-1)
                    for z, u in zip(sp.points, c): p = [0, 0, 0, 1]; p[ax] = h; p[a[0]], p[a[1]] = u; z.co = p
    w = bpy.data.objects.new('WIRE BODY', cu); P.root.objects.link(w); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(w.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.name = 'Wire body'; bpy.data.objects.remove(w); bpy.data.curves.remove(cu); print('wire faces', len(me.polygons)); w = bpy.data.objects.new('WIRE BODY', me); P.root.objects.link(w); w.visible_shadow = False; w['wire'] = 1; w.parent = P.top
    for q in ('hide_render', 'hide_viewport'): driven(w, q, None, ct, 'w < .5 or e > .01', w='wireframe', e='explode')
    P.timeline = timeline
def timeline(S, ct):
    """frames 241 to 1680: 8 seconds for each mode, after the 8-second take-apart animation"""
    S.frame_end = 1680; S.cycles.transparent_max_bounces = 40; ed = bpy.context.preferences.edit; old = ed.keyframe_new_interpolation_type; ed.keyframe_new_interpolation_type = 'LINEAR'
    def key(p, f, v): ct[p] = v; ct.keyframe_insert(f'["{p}"]', frame=f)
    key('flow', 1, 0)
    for i in range(6): key('flow', 241+i*240, i+1)
    for fc in curves(ct):
        if fc.data_path == '["flow"]':
            for q in fc.keyframe_points: q.interpolation = 'CONSTANT'
    for f, v in ((1, 0.), (240, 0.), (264, 1.), (1680, 1.)): key('xray', f, v)
    key('flow_time', 1, 0.); key('flow_time', 1680, 56.); key('wheel_angle', 1, 0.); key('wheel_angle', 241, 0.); key('wheel_angle', 1200, 60.); key('wheel_angle', 1680, 60.)
    for f, v in ((480, 1440.), (960, 1440.+2880*1.0), (1680, 1440.+2880)): key('engine_angle', f, v)           # stands still in pure electric mode, runs for cruise and full power
    ed.keyframe_new_interpolation_type = old
    for p, v in (('flow', 0), ('xray', 0.), ('flow_time', 0.), ('wheel_angle', 0.), ('engine_angle', 0.)): ct[p] = v
    for b in S.collection.all_objects:
        if b.get('view') == 'Three-quarter': S.timeline_markers.new('Take apart', frame=1); [S.timeline_markers.new(n, frame=241+i*240) for i, n in enumerate(('Pure electric', 'Cruise', 'Full power', 'Braking', 'Charging', 'V2L'))]; break
def curves(o):
    a = o.animation_data.action
    if hasattr(a, 'fcurves') and len(getattr(a, 'fcurves', ())): return list(a.fcurves)
    return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
