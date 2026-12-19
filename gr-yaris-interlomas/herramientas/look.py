# Free cinematic finishing pass driven by the 3D depth map.
# look.py img depth16.png mask.png out.jpg zf k rmax_bg rmax_car [dust.png]
import sys, cv2, numpy as np
img_p, dep_p, msk_p, out_p = sys.argv[1:5]
zf, k, rbg, rcar = map(float, sys.argv[5:9]); dust_p = sys.argv[9] if len(sys.argv) > 9 else None
im = cv2.imread(img_p).astype(np.float32) / 255; H, W = im.shape[:2]
dep = cv2.resize(cv2.imread(dep_p, cv2.IMREAD_UNCHANGED), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32)
car = cv2.resize(cv2.imread(msk_p, 0), (W, H), interpolation=cv2.INTER_NEAREST) > 127
sky = dep >= 65535; z = np.where(sky, 80.0, dep / 1000.0); ground = (~sky) & (~car)
# horizon row: lowest sky row in the middle band (render), used for grads
cols = [c for c in sky.T if c.any()]; hz = int(np.median([np.max(np.where(c)[0]) for c in cols])) if cols else H // 2
carf = cv2.GaussianBlur(car.astype(np.float32), (0, 0), 3)
# ---- grade before blur (light lives in the scene) ----
yy = np.arange(H, dtype=np.float32)[:, None] / H
grad_sky = np.clip(0.68 + 0.32 * (yy / max(hz / H, 0.05)), 0.68, 1.0)            # graduated ND over the sky
grad_gnd = np.clip(1.0 - 0.30 * np.clip((yy - hz / H) / max(1 - hz / H, 0.05), 0, 1) ** 0.7, 0.70, 1.0)
gnd_soft = cv2.GaussianBlur(ground.astype(np.float32), (0, 0), 6)
mul = np.where(yy < hz / H, grad_sky, 1.0) * (1 - gnd_soft * (1 - 0.74 * grad_gnd))
# contact shadow / ambient occlusion under the car
ao = cv2.GaussianBlur(cv2.dilate(car.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), W / 90)
mul *= 1 - 0.38 * ao * gnd_soft
im *= (mul * (1 - carf) + carf)[:, :, None]
# car punch: local contrast (sheen) only on the body
blr = cv2.GaussianBlur(im, (0, 0), W / 90)
im = im + (0.30 * carf)[:, :, None] * (im - blr)
# ---- depth of field from the 3D depth ----
r = np.abs(1 / zf - 1 / np.maximum(z, 0.05)) * k
r = np.where(car, np.minimum(r, rcar), np.minimum(r, rbg))
levels = [0, 1.5, 3, 6, 10, 16, 24, 36]
levels = [l for l in levels if l <= max(rbg, rcar) * 1.01] + ([max(rbg, rcar)] if max(rbg, rcar) not in levels else [])
levels = sorted(set(levels))
w_bg = (~cv2.dilate(car.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)).astype(np.float32)
stack = []
for l in levels:
    if l == 0: stack.append(im); continue
    s = l / 2
    b_all = cv2.GaussianBlur(im, (0, 0), s)
    nb = cv2.GaussianBlur(im * w_bg[:, :, None], (0, 0), s) / np.maximum(cv2.GaussianBlur(w_bg, (0, 0), s), 1e-3)[:, :, None]
    stack.append(np.where(car[:, :, None], b_all, nb))
out = np.zeros_like(im); lv = np.array(levels, np.float32)
idx = np.clip(np.searchsorted(lv, r) , 1, len(lv) - 1); lo = lv[idx - 1]; hi = lv[idx]; t = np.clip((r - lo) / np.maximum(hi - lo, 1e-3), 0, 1)
for i in range(1, len(lv)):
    sel = (idx == i)[:, :, None]; tt = t[:, :, None]
    out = np.where(sel, stack[i - 1] * (1 - tt) + stack[i] * tt, out)
im = out
# ---- lens: halation/bloom, dirt, CA, vignette ----
small = cv2.resize(im, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
hl = np.clip(small - 0.72, 0, 1) * 3
bloom = cv2.resize(cv2.GaussianBlur(hl, (0, 0), W / 160), (W, H)) * np.array([0.85, 0.95, 1.05], np.float32)
im = 1 - (1 - im) * (1 - 0.16 * bloom)
if dust_p:
    d = cv2.resize(cv2.imread(dust_p), (W, H)).astype(np.float32) / 255
    lum = cv2.resize(cv2.GaussianBlur(small.mean(2), (0, 0), W / 60), (W, H))[:, :, None]
    im = 1 - (1 - im) * (1 - 0.22 * d * np.clip(lum * 1.3, 0.2, 1))
def scale(ch, s):
    M = np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H / 2 * (1 - s)]]); return cv2.warpAffine(ch, M, (W, H), borderMode=cv2.BORDER_REFLECT)
im[:, :, 2] = scale(im[:, :, 2], 1.0012); im[:, :, 0] = scale(im[:, :, 0], 0.9988)
xx = (np.arange(W, dtype=np.float32)[None, :] / W - 0.5) * 1.6; vy = yy - 0.5
vig = np.clip(1 - 0.42 * (xx ** 2 + vy ** 2) ** 1.2, 0, 1)
im *= vig[:, :, None]
# ---- tone: filmic contrast, deep blacks, slight desaturation, cool shadows ----
im = np.clip(im, 0, 1)
L = im.mean(2, keepdims=True)
im = L + (im - L) * 0.86
im = np.clip((im - 0.035) / 0.95, 0, 1)
im = im * im * (3 - 2 * im) * 0.35 + im * 0.65               # gentle S-curve
im[:, :, 0] += 0.018 * (1 - L[:, :, 0]); im[:, :, 2] -= 0.010 * (1 - L[:, :, 0])
# ---- grain ----
g = cv2.GaussianBlur(np.random.default_rng(7).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8) * 0.028
im = im + g[:, :, None] * (0.6 + 0.4 * (1 - L))
cv2.imwrite(out_p, np.clip(im * 255, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])
print('ok', out_p, 'horizon', hz)
