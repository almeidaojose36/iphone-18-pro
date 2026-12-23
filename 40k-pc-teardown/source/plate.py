"""Cleans the lifestyle photo for use as the room: removes the photographed PC, rebuilds what it hid, extends both sides.
python plate.py photo out.png      (coordinates are in a 1600 px square; output is 2880 x 1600, photo centred)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src = Image.open(sys.argv[1]).convert('RGB').resize((1600, 1600), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2)); A = np.asarray(src, float).copy(); rng = np.random.default_rng(2)

def smooth(v, k):
    p = np.pad(v, ((k, k), (0, 0)), 'edge'); return np.stack([np.convolve(p[:, i], np.ones(2*k+1)/(2*k+1), 'valid') for i in range(3)], 1)
F = A.copy()
def fill(y0, y1, L, R, k=0, x0=262, x1=975, lift=0.):
    """each row blends from a clean sample left of the PC (columns L) to one right of it (columns R)"""
    l, r = (smooth(np.median(A[y0:y1, a:b], axis=1), k) for a, b in (L, R)); t = np.linspace(0, 1, x1-x0)[None, :, None]; F[y0:y1, x0:x1] = l[:, None]*(1-t)+r[:, None]*t+lift*np.sin(np.pi*t)
fill(895, 967, (8, 60), (985, 1060)); fill(967, 1030, (215, 258), (985, 1040)); fill(1030, 1431, (205, 258), (985, 1040), 4); fill(1431, 1569, (228, 260), (988, 1050), 2, lift=9)
# foot of the monitor stand and the front of the tablet's keyboard, both partly hidden by the PC in the photo
im = Image.fromarray(np.clip(F, 0, 255).astype('uint8')); d = ImageDraw.Draw(im)
d.polygon([(727, 908), (893, 908), (911, 929), (709, 929)], fill=(176, 178, 206)); d.polygon([(709, 929), (911, 929), (911, 934), (709, 934)], fill=(120, 122, 156)); d.line([(728, 910), (892, 910)], fill=(110, 112, 140), width=2)
d.polygon([(262, 929), (412, 912), (420, 931), (262, 948)], fill=(44, 34, 54)); d.polygon([(262, 929), (410, 912), (411, 915), (262, 932)], fill=(176, 170, 190)); d.polygon([(262, 944), (420, 928), (424, 933), (262, 952)], fill=(150, 142, 162)); d.polygon([(262, 951), (424, 934), (424, 937), (262, 954)], fill=(70, 60, 82))
im = im.filter(ImageFilter.GaussianBlur(.9)); m = Image.new('L', (1600, 1600), 0); md = ImageDraw.Draw(m)
md.polygon([(267, 917), (470, 904), (700, 909), (970, 928), (972, 1431), (980, 1431), (985, 1569), (262, 1569), (262, 1431), (267, 1431)], fill=255); m = m.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.6))
A = np.asarray(Image.composite(im, src, m), float)
# --- the stand is a real 3D block in the scenes, so its top is unwrapped into a texture and then removed from the picture
c = [(215, 1429), (1080, 1429), (1159, 1567), (108, 1567)]; Q = [(0, 0), (512, 0), (512, 512), (0, 512)]; M_ = []; r_ = []
for (u, w), (px, py) in zip(Q, c): M_ += [[u, w, 1, 0, 0, 0, -px*u, -px*w], [0, 0, 0, u, w, 1, -py*u, -py*w]]; r_ += [px, py]
Image.fromarray(np.clip(A, 0, 255).astype('uint8')).transform((512, 512), Image.PERSPECTIVE, np.linalg.solve(np.array(M_, float), np.array(r_, float)), Image.BICUBIC).filter(ImageFilter.GaussianBlur(5)).save(sys.argv[2].replace('plate', 'stand'))
t = np.linspace(0, 1, 1110)[None, :, None]; l = smooth(np.median(A[:, 62:88], axis=1), 1)[:, None]; rr = smooth(np.median(A[:, 1168:1180], axis=1), 1)[:, None]; hold = smooth(np.median(A[1408:1418, 80:1190], axis=0), 6); hold[1010:] = hold[1010]
A[1498:, 80:1190] = (l*(1-t)+rr*t)[1498:]; A[1418:1498, 80:1190] = hold[None]
# --- widen: mirror both sides, then tidy what would look doubled
X0 = 640; P = np.concatenate([A[:, X0-1::-1], A, A[:, :-X0-1:-1]], 1); W = P.shape[1]; C = lambda x: x+X0
def lay(y0, y1, x0, x1, rows, f0=0, f1=0):
    """cover x0..x1 (photo coordinates) with one colour per row, feathering each end"""
    n = np.arange(x0, x1); a = np.ones(len(n)); a = np.minimum(a, (n-x0+1)/f0) if f0 else a; a = np.minimum(a, (x1-n)/f1) if f1 else a; a = np.clip(a, 0, 1)[None, :, None]
    s_ = P[y0:y1, C(x0):C(x1)]; P[y0:y1, C(x0):C(x1)] = s_*(1-a)+rows[:, None]*a
row = lambda y0, y1, x0, x1, k=0: smooth(np.median(A[y0:y1, x0:x1], axis=1), k)
# left: complete the headphones about their own axis, leave the tower dark beside them, no second tablet
dark = np.array([15, 10, 26.])+np.array([9, 4, 15.])*np.clip((760-np.arange(620, 893))/140, 0, 1)[:, None]
lay(646, 893, -205, 2, dark[26:], 10, 0)
ax = 56; n = 100; src_ = np.stack([A[598:893, min(2*ax-x, 199)] for x in range(-n, 0)], 1); al = np.clip((np.arange(n)-6)/22, 0, 1)[None, :, None]
P[598:893, C(-n):C(0)] = P[598:893, C(-n):C(0)]*(1-al)+src_*al
lay(784, 893, -206, 6, dark[164:], 0, 6); P[596:650, C(-134):C(-72)] = P[596:650, C(-160):C(-159)]; P[778:893, C(-240):C(-196)] = P[770:771, C(-240):C(-196)]; P[893:900, C(-240):C(-196)] = P[893:900, C(-400):C(-356)]
desk = row(893, 1000, 40, 62); lay(893, 1000, -640, 40, desk, 0, 30)
calm = lambda c: np.concatenate([c[:110], smooth(c, 45)[110:]]); wl = row(0, 893, 262, 285, 2); wl[770:] = wl[769]; wl = calm(wl); lay(0, 893, -640, -244, wl, 0, 26); lay(772, 893, -640, -236, wl[772:], 0, 2)
und = row(1000, 1600, 150, 190, 2); und[430:] = row(1430, 1600, 62, 86, 1); und[415:498] = und[414]; lay(1000, 1600, -640, -110, und, 0, 30)
# right: plain wall and desk past the second tower, a rounded headrest instead of the mirrored point
wr = row(0, 1000, 1285, 1300, 2); wr[:880] = calm(wr[:880]); lay(0, 1000, 1905, 2240, wr, 26, 0)
ur = row(1000, 1600, 1030, 1060, 2); ur[430:] = row(1430, 1600, 1170, 1180, 1); ur[415:498] = ur[414]; lay(1000, 1600, 2105, 2240, ur, 26, 0)
im = Image.fromarray(np.clip(P, 0, 255).astype('uint8')); big = im.crop((C(1440), 600, C(1760), 1000)).resize((1280, 1600), Image.LANCZOS); d = ImageDraw.Draw(big)
top = [(1476, 850), (1480, 828), (1489, 812), (1498, 800)]+[(1600-101*np.cos(a)**.62, 800-128*np.sin(a)**.9) for a in np.linspace(0, np.pi/2, 40)]
L_ = [((x-1440)*4, (y-600)*4) for x, y in top]; R_ = [(1280-x, y) for x, y in L_[::-1]]
d.polygon(L_+R_, fill=(13, 11, 20)); d.line(L_, fill=(92, 34, 100), width=7, joint='curve'); d.line(R_, fill=(92, 34, 100), width=7, joint='curve')
im.paste(big.resize((320, 400), Image.LANCZOS), (C(1440), 600)); P = np.asarray(im, float)
y, x = np.mgrid[0:1600, 0:W]; v = np.clip((np.abs(x-W/2)-980)/460, 0, 1); P = P*(1-.6*v*v*(3-2*v))[..., None]+rng.normal(0, 1.1, (1600, W))[..., None]
Image.fromarray(np.clip(P, 0, 255).astype('uint8')).save(sys.argv[2])
