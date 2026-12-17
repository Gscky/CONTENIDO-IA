# Toma 3 v6: cámara baja en medio de la pista, a la altura del vértice (un poco hacia la salida), sigue al auto con paneo y zoom
import math, numpy as np
src = open('prep_v4.py').read().split('# ---------- movimiento ----------')[0]
exec(src)                                   # pista, pt(), d_line(), H(), u_of_xz(), env_v4.bin
us = np.arange(-120, Lc + 110, 0.1); line = np.array([pt(u, d_line(u)) for u in us])
seg = np.linalg.norm(np.diff(line, axis=0), axis=1); cum = np.concatenate([[0], np.cumsum(seg)])
def at(s):
    i = int(np.clip(np.searchsorted(cum, s) - 1, 0, len(line) - 2)); f = (s - cum[i]) / seg[i]
    return line[i] * (1 - f) + line[i + 1] * f, (line[i + 1] - line[i]) / seg[i], us[i]
u_apex = Lc * 0.5
v = 110 / 3.6
s_apex = cum[np.searchsorted(us, u_apex)]
T0, T1 = -1.5, 0.6                               # segundos respecto al vértice
cam = pt(Lc * 0.6, 0.0); cam[1] += 0.8           # medio de la pista, 0,8 m, un poco después del vértice
KEY = {'F1': -1.5, 'F2': -0.5, 'F3': 0.15, 'F4': 0.42}
def steer_roll(t):
    # entra girando, máximo en el vértice, endereza a la salida
    k = np.interp(t, [-1.5, -0.5, -0.15, 0.15, 0.42, 0.8], [3, 9, 10, 6, 3, 0])
    r = np.interp(t, [-1.5, -0.5, -0.15, 0.15, 0.42, 0.8], [0, -2.3, -2.5, -2.0, -1.0, 0])
    return float(k), float(r)
def fov(t):  # zoom de mano: teleobjetivo lejos, abre al pasar
    return float(np.interp(t, [-1.5, -0.5, -0.1, 0.15, 0.42, 0.6], [14, 26, 45, 70, 56, 50]))
def line_for(t):
    s = s_apex + v * t; p, h, u = at(s); hh = np.array([h[0], 0, h[2]]); hh /= np.linalg.norm(hh)
    yaw = math.degrees(math.atan2(hh[2], -hh[0])); pitch = math.degrees(math.atan2(-h[1], math.hypot(h[0], h[2])))
    st, rl = steer_roll(t); spin = math.degrees(v * (t - T0) / 0.31)
    tg = p + np.array([0, 0.7, 0])
    return f"{p[0]:.4f} {p[2]:.4f} {yaw:.4f} {spin:.2f} {st:.3f} {rl:.3f} 0 0 {pitch:.3f} {p[1]:.4f} {cam[0]:.4f} {cam[1]:.4f} {cam[2]:.4f} {tg[0]:.4f} {tg[1]:.4f} {tg[2]:.4f} {fov(t):.2f} 0", u, p
N = int((T1 - T0) * 24) + 1
with open('frames_v6.txt', 'w') as f:
    for i in range(N): f.write(line_for(T0 + i / 24)[0] + "\n")
with open('frames_v6_key.txt', 'w') as f:
    for k, t in KEY.items():
        l, u, p = line_for(t); f.write(l + "\n"); print(k, 't', t, 'u', round(u, 1), 'dist cam', round(float(np.linalg.norm(p - cam)), 1), 'steer/roll', steer_roll(t), 'fov', fov(t))
print('frames', N)
