"""Extra materials for the engine, on top of common.materials()."""
from common import *
import common, detail
def materials():
    common.materials()
    H = {k: grain(k, i+20) for i, k in enumerate(('cast', 'brush', 'powder', 'smudge'))}; N = {k: normal_img('eng_'+k, H[k], s) for k, s in (('cast', .16), ('brush', .05), ('powder', .16))}
    def m(k, name, col, metal, rough, kind=None, scale=50, amp=.14, tint=.04, nstr=.8, **q):
        if k in M: bpy.data.materials.remove(M[k])
        if not kind: return mat(k, name, col, metal, rough, **q)
        t = img(k+'_col', np.clip((1+H[kind]*tint+H['smudge']*tint*.3)[..., None]*np.array(col, float), 0, 255)); return mat(k, name, col, metal, rough, tex=t, ntex=N[kind], nstr=nstr, rtex=rough_img(k+'_rgh', rough, metal, H[kind]*.7+H['smudge']*.1, amp), uv=boxuv(scale), **q)
    m('alu', 'Sand-cast aluminium', (168, 170, 174), .92, .38, 'cast', 34); m('alu2', 'Cast aluminium, darker', (140, 142, 146), .9, .45, 'cast', 34); m('cover', 'Bead-blasted aluminium', (190, 192, 195), .92, .36, 'powder', 60, nstr=.4); m('mach', 'Machined face', (208, 209, 212), 1, .24, 'brush', 50, .14, .02, .5)
    m('iron', 'Cast iron', (92, 88, 85), .8, .5, 'cast', 34); m('exh', 'Heat-tinted stainless steel', (172, 160, 148), 1, .26, 'brush', 120, .1, .03, .3); m('exh2', 'Blued stainless steel', (140, 130, 129), 1, .28, 'brush', 120, .1, .03, .3); m('steel', 'Bolt steel', (196, 195, 192), 1, .25, 'brush', 30, .14, .02, .4); m('forged', 'Forged steel', (134, 134, 138), .95, .36, 'cast', 40); m('ground', 'Ground steel', (214, 214, 216), 1, .12)
    m('frame', 'Brushed steel tube', (158, 155, 150), 1, .34, 'brush', 160, .1, .015, .3); m('blk', 'Black moulded nylon', (24, 24, 26), 0, .46, 'cast', 50, .1, 0.01, .4); m('rubber', 'Rubber hose', (20, 20, 21), 0, .58, 'cast', 30, .1, .02, .5); m('belt', 'Ribbed belt', (17, 17, 18), 0, .66); m('hv', 'High-voltage orange', (236, 92, 16), 0, .4); m('hvd', 'Orange connector', (222, 82, 14), 0, .46, 'cast', 50, .1, .02, .3)
    m('lam', 'Laminated core steel', (150, 150, 153), .95, .34); m('copperw', 'Enamelled copper', (190, 98, 48), .9, .26); m('capb', 'Black capacitor', (22, 22, 25), 0, .34, coat=.3); m('gask', 'Steel gasket', (70, 74, 82), .7, .4); m('hone', 'Honed cylinder wall', (120, 121, 124), 1, .22); m('chain', 'Timing chain', (88, 88, 92), .95, .34); m('bronze', 'Bronze bearing', (186, 142, 78), 1, .26); m('dark', 'Shadowed inside', (24, 24, 26), .1, .7)
    n = 256; y, x = np.mgrid[0:n, 0:n]/n*8; hx = np.clip(1-((((x+.5*(np.floor(y) % 2)) % 1)-.5)**2+((y % 1)-.5)**2)/.16, 0, 1)**.7; mat('shield', 'Dimpled heat shield', (206, 204, 199), 1, .24, ntex=normal_img('shield_dimples', hx, 1.6), uv=boxuv(62))
    w = np.sin(np.arange(512)/512*2*pi*64)[:, None].repeat(512, 1); M_ = normal_img('lamination', w, .9); mat('lamx', 'Rotor and stator laminations', (158, 158, 161), .95, .32, ntex=M_, uv=lambda p, n: (p[1]/60, p[0]/60))
    m('friction', 'Friction lining', (74, 66, 58), 0, .74, 'cast', 24, .06, .03, 1.); m('spring', 'Painted damper spring', (56, 92, 150), .3, .36); m('sic', 'Power module resin', (30, 31, 34), 0, .42, 'powder', 40, .06, .02, .5); m('altwire', 'Varnished winding', (122, 58, 30), .8, .34)
    gas_mat(); detail.CELLS[0] = ('IGBT', '95kW', '')
