"""one-off: traces the CYBERCAB lettering from the rear photo (or plate) into lettering.json. needs contourpy"""
import sys, json, numpy as np; from PIL import Image, ImageFilter; import contourpy; from shapely.geometry import Polygon, Point
src, out = sys.argv[1:3]; im = Image.open(src).convert('RGB').crop((280, 340, 740, 412)); k = 8; im = im.resize((im.width*k, im.height*k), 3).filter(ImageFilter.GaussianBlur(3)); g = np.asarray(im.convert('L'), float)
bg = np.asarray(Image.fromarray(np.uint8(np.asarray(im.convert('L')))).filter(ImageFilter.MaxFilter(3)).resize((58, 9)).resize(im.size, 3), float); bg = np.median(g, axis=0, keepdims=True); f = g/bg
R = [Polygon(l) for l in contourpy.contour_generator(z=f).lines(.66) if len(l) > 12]; R = [r.buffer(0) for r in R if r.is_valid and r.area > 250]; outer = [r for r in R if sum(o.contains(r.representative_point()) for o in R if o is not r) % 2 == 0]; res = []
for o in outer: h = [r for r in R if r is not o and o.contains(r)]; res.append((o, h))
x0 = min(o.bounds[0] for o, _ in res); x1 = max(o.bounds[2] for o, _ in res); y0 = min(o.bounds[1] for o, _ in res); y1 = max(o.bounds[3] for o, _ in res); w = x1-x0; T = lambda p: [[round((x-(x0+x1)/2)/w, 5), round(((y0+y1)/2-y)/w, 5)] for x, y in p.simplify(1.1).exterior.coords]
json.dump([dict(o=T(o), h=[T(h) for h in hs]) for o, hs in res], open(out, 'w')); print(len(res), 'shapes', w/k, (y1-y0)/k, sum(len(T(o)) for o, _ in res))
