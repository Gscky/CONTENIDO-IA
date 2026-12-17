import math, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
exec(open('prep_v6.py').read().split("N = int(")[0])
KEY = {'1': -2.0, '2': -0.5, '3': 0.15, '4': 0.42}
FOVK = {'1': 24, '2': 30, '3': 70, '4': 56}
fig, ax = plt.subplots(figsize=(12, 9), dpi=110); ax.set_facecolor('#e9eee4')
U = np.arange(-90, Lc + 70, 1.0)
for d, c, w in [(HW, '#333', 1.5), (-HW, '#333', 1.5)]:
    P = np.array([pt(u, d) for u in U]); ax.plot(P[:, 0], P[:, 2], c, lw=w)
A = np.array([[*pt(u, -HW)[[0, 2]]] for u in U] + [[*pt(u, HW)[[0, 2]]] for u in U[::-1]]); ax.fill(A[:, 0], A[:, 1], '#8d8d8d', zorder=0)
K = np.array([pt(u, -HW - 0.6) for u in np.arange(KERB[0], KERB[1], 0.5)]); ax.plot(K[:, 0], K[:, 2], color='#2b59c3', lw=5, solid_capstyle='butt', label='piano (azul/blanco)')
L = np.array([pt(u, d_line(u)) for u in U]); ax.plot(L[:, 0], L[:, 2], 'r--', lw=1.5, label='trazado del auto')
tw = pt(-60, HW + 10); ax.add_patch(plt.Rectangle((tw[0] - 4, tw[2] - 4), 8, 8, color='#1f3a93')); ax.text(tw[0] + 6, tw[2], 'TORRE (única)', fontsize=10, color='#1f3a93', weight='bold')
ax.plot(cam[0], cam[2], 'k^', ms=12); ax.text(cam[0] + 42, cam[2] + 16, 'CÁMARA 0,8 m\nmedio de la pista\nfija: solo gira y hace zoom', fontsize=9, weight='bold')
cols = {'1': '#d35400', '2': '#8e44ad', '3': '#16a085', '4': '#2c3e50'}
for k, t in KEY.items():
    s = s_apex + v * t; p, h, u = at(s); hh = np.array([h[0], 0, h[2]]); hh /= np.linalg.norm(hh); r = right_of(hh)
    st, rl = steer_roll(t)
    corners = [p + hh * 2.0 + r * 0.9, p + hh * 2.0 - r * 0.9, p - hh * 2.0 - r * 0.9, p - hh * 2.0 + r * 0.9]
    CC = np.array([[q[0], q[2]] for q in corners]); ax.fill(CC[:, 0], CC[:, 1], color=cols[k], alpha=0.9, zorder=5)
    ax.annotate('', xy=(p[0] + hh[0] * 5, p[2] + hh[2] * 5), xytext=(p[0], p[2]), arrowprops=dict(arrowstyle='->', color=cols[k], lw=2))
    d = p - cam; dist = math.hypot(d[0], d[2]); ang = math.atan2(d[2], d[0]); hf = math.radians(FOVK[k] / 2); R = min(dist + 8, 70)
    ax.fill([cam[0], cam[0] + R * math.cos(ang - hf), cam[0] + R * math.cos(ang + hf)], [cam[2], cam[2] + R * math.sin(ang - hf), cam[2] + R * math.sin(ang + hf)], color=cols[k], alpha=0.12, zorder=1)
    OFF={'1':(-4,0),'2':(-6,-6),'3':(-8,-10),'4':(-8,6)}[k]; ax.text(p[0] + OFF[0], p[2] + OFF[1], f'CUADRO {k}\n{dist:.0f} m · ruedas {st:.0f}° izq · incl. {abs(rl):.1f}°', fontsize=9, color=cols[k], weight='bold', zorder=6)
ax.text(pt(-80, 0)[0], pt(-80, 0)[2] - 6, 'CRESTA\n(baja hacia la curva)', fontsize=9, ha='center')
ax.text(pt(Lc + 55, 0)[0] + 6, pt(Lc + 55, 0)[2], 'RECTA DE SALIDA', fontsize=9)
ax.set_aspect('equal'); ax.invert_xaxis(); ax.legend(loc='lower left', fontsize=9); ax.set_title('Toma 3 · plano desde arriba: cámara fija, posiciones del auto y campo de visión de cada cuadro', fontsize=12)
ax.set_xticks([]); ax.set_yticks([]); plt.tight_layout(); plt.savefig('plano_toma3_v6.png'); print('ok')
