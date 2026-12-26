"""python build.py <out> [KEYS] : the DGX B200 next to DGX H200, DGX B300 and GB200 NVL72, all at true scale. Uses the parts of the teardown one folder up."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from common import *; from studio import Project, at
import studio as st, shell as sh, net as nt, rear as rr, machines as mc, hopper as hp
from gpumod import gpu; from fan import fan; from drive import drive; from front import front; from psu import psu; from deck import deck
reset(); P = Project('DGX B200 comparison', 'nvidia_dgx_comparison'); materials(); mc.looks(); lights(st); V = (.62, -1, .4)
# parts of the teardown that the machines borrow; they get no scene of their own here
FN, PS, IO, OP, NT, NC, M2 = fan(), psu(), nt.io(), nt.osfp(), nt.net(), nt.nic(), nt.m2c(); FT, DK = front(FN, drive()), deck(gpu()); HB = hp.hopper(hp.h100())
SH = [sh.side(1), sh.side(-1), sh.lid(), rr.rear()]
HC = P.add(mc.h2cooler(cooler), V); H2 = P.add(mc.dgxh200(HB, HC, PS, IO, OP, NC, M2), V, (.7, -1, .5)); B2 = P.add(mc.outside(FT, *SH, PS, IO, OP, NT, NC, M2, DK), V); B3 = P.add(mc.dgxb300(FN, PS), V, (.7, -1, .4))
CT, SW, PW, TR = P.add(mc.compute(), (.4, -1, .5)), P.add(mc.switch(), (.4, -1, .5)), P.add(mc.shelf(), (.4, -1, .5)), P.add(mc.tor(), (.4, -1, .5)); NV = P.add(mc.rack(CT, SW, PW, TR), (.7, -1, .25), (.8, -1, .3)); GE = P.add(mc.scale(H2, B2), (.3, -1, .25))
if len(sys.argv) < 3 or sys.argv[2] != 'PARTS':
    for c, n, x, z, t in ((H2, 'DGX H200', -1180, mc.H8, '8U, 356 mm tall. The generation before.'), (B2, 'DGX B200', -520, 222, '10U, 444 mm tall, cooled by air.'), (B3, 'DGX B300', 140, mc.H10, '10U with twelve power supplies.'), (NV, 'GB200 NVL72', 860, 0, 'A full rack with 72 GPUs, cooled by liquid.')):
        P.place(c, n, at(None, x, 0, z), ({-1180: -420, -520: -140, 140: 140, 860: 420}[x], 0, 0), 0, 1, t)          # one row per machine; each comes apart in its own scene
    P.view['ALL'] = ((.25, -1, .2), (.35, -1, .3))
keep = {c.scene for c in P.C.values()} | {P.PC, P.base}         # the borrowed parts live on as linked copies; drop their own scenes
for sc in list(bpy.data.scenes):
    if sc not in keep and P.PC: [bpy.data.objects.remove(o) for c in list(sc.collection.children_recursive) for o in list(c.objects) if not any(q in keep for q in o.users_scene)]; bpy.data.scenes.remove(sc)
P.save(sys.argv[1])
