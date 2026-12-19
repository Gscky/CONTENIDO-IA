// Clay animation renderer for the GR Yaris model.
// anim car.bin env.bin frames.txt outdir W H
// car.bin: nv nt | V[nv] | T[nt] | C[nt] | G[nv] (uint8: 0 body, 1 RR, 2 RL, 3 FR, 4 FL, 5 shadow)
// frames.txt per line: carx carz yaw spin steer roll camx camy camz tx ty tz fov black
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct { float x, y, z; } v3;
static v3 sub(v3 a, v3 b) { return (v3){a.x - b.x, a.y - b.y, a.z - b.z}; }
static v3 crs(v3 a, v3 b) { return (v3){a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
static float dt(v3 a, v3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; }
static v3 nrm(v3 a) { float l = sqrtf(dt(a, a)); if (l < 1e-12f) l = 1; return (v3){a.x / l, a.y / l, a.z / l}; }
typedef struct { int nv, nt; v3 *V; int *T; float *C; unsigned char *G; } mesh;
static mesh load(const char *p, int groups) {
  mesh m; FILE *f = fopen(p, "rb"); if (!f) { fprintf(stderr, "no %s\n", p); exit(1); }
  if (fread(&m.nv, 4, 1, f) != 1 || fread(&m.nt, 4, 1, f) != 1) exit(1);
  m.V = malloc(sizeof(v3) * m.nv); m.T = malloc(12L * m.nt); m.C = malloc(12L * m.nt); m.G = NULL;
  if (fread(m.V, sizeof(v3), m.nv, f) != (size_t)m.nv) exit(1);
  if (fread(m.T, 12, m.nt, f) != (size_t)m.nt) exit(1);
  if (fread(m.C, 12, m.nt, f) != (size_t)m.nt) exit(1);
  if (groups) { m.G = malloc(m.nv); if (fread(m.G, 1, m.nv, f) != (size_t)m.nv) exit(1); }
  fclose(f); return m;
}
static int W, H; static float *Z; static unsigned char *img; static unsigned char *M; static int curid; static v3 cam, fw, rt, up2; static float Fp; static v3 L;
static void rast(float *sx, float *sy, float *sz, float *col, float sh) {
  int x0 = (int)floorf(fminf(sx[0], fminf(sx[1], sx[2]))), x1 = (int)ceilf(fmaxf(sx[0], fmaxf(sx[1], sx[2])));
  int y0 = (int)floorf(fminf(sy[0], fminf(sy[1], sy[2]))), y1 = (int)ceilf(fmaxf(sy[0], fmaxf(sy[1], sy[2])));
  if (x1 < 0 || y1 < 0 || x0 >= W || y0 >= H) return; if (x0 < 0) x0 = 0; if (y0 < 0) y0 = 0; if (x1 >= W) x1 = W - 1; if (y1 >= H) y1 = H - 1;
  float area = (sx[1] - sx[0]) * (sy[2] - sy[0]) - (sx[2] - sx[0]) * (sy[1] - sy[0]); if (fabsf(area) < 1e-9f) return;
  for (int py = y0; py <= y1; py++) for (int px = x0; px <= x1; px++) {
    float X = px + 0.5f, Y = py + 0.5f;
    float w0 = ((sx[1] - X) * (sy[2] - Y) - (sx[2] - X) * (sy[1] - Y)) / area;
    float w1 = ((sx[2] - X) * (sy[0] - Y) - (sx[0] - X) * (sy[2] - Y)) / area;
    float w2 = 1 - w0 - w1; if (w0 < 0 || w1 < 0 || w2 < 0) continue;
    float z = 1.f / (w0 / sz[0] + w1 / sz[1] + w2 / sz[2]); int k = py * W + px;
    if (z < Z[k]) { Z[k] = z; M[k] = (unsigned char)curid; for (int j = 0; j < 3; j++) img[3 * k + j] = (unsigned char)fminf(255, 255 * col[j] * sh); }
  }
}
static void draw(v3 *P, int *T, float *C, int nt, int flat) {
  const float NEAR = 0.01f;
  for (int t = 0; t < nt; t++) {
    v3 a = P[T[3 * t]], b = P[T[3 * t + 1]], c = P[T[3 * t + 2]];
    v3 n = nrm(crs(sub(b, a), sub(c, a))); v3 Q[3] = {a, b, c}; v3 q[3];
    int nb = 0; for (int k = 0; k < 3; k++) { v3 d = sub(Q[k], cam); q[k] = (v3){dt(d, rt), dt(d, up2), dt(d, fw)}; if (q[k].z < NEAR) nb++; }
    if (nb == 3) continue;
    v3 vd = nrm(sub(a, cam)); if (dt(n, vd) > 0) n = (v3){-n.x, -n.y, -n.z};
    float sh = 0.30f + 0.70f * fmaxf(0.f, dt(n, L)); if (sh > 1) sh = 1; if (flat) sh = 1.f;
    v3 poly[4]; int m = 0;
    for (int k = 0; k < 3; k++) {   // Sutherland-Hodgman against z = NEAR
      v3 A = q[k], B = q[(k + 1) % 3]; int ia = A.z >= NEAR, ib = B.z >= NEAR;
      if (ia) poly[m++] = A;
      if (ia != ib) { float u = (NEAR - A.z) / (B.z - A.z); poly[m++] = (v3){A.x + (B.x - A.x) * u, A.y + (B.y - A.y) * u, NEAR}; }
    }
    float sx[4], sy[4], sz[4];
    for (int k = 0; k < m; k++) { sx[k] = W / 2.f + poly[k].x / poly[k].z * Fp; sy[k] = H / 2.f - poly[k].y / poly[k].z * Fp; sz[k] = poly[k].z; }
    for (int k = 1; k + 1 < m; k++) { float X[3] = {sx[0], sx[k], sx[k + 1]}, Y[3] = {sy[0], sy[k], sy[k + 1]}, Zs[3] = {sz[0], sz[k], sz[k + 1]}; rast(X, Y, Zs, &C[3 * t], sh); }
  }
}
int main(int argc, char **argv) {
  mesh car = load(argv[1], 1), env = load(argv[2], 0);
  FILE *fr = fopen(argv[3], "r"); const char *od = argv[4]; W = atoi(argv[5]); H = atoi(argv[6]);
  Z = malloc(sizeof(float) * W * H); img = malloc(3L * W * H); M = malloc((size_t)W * H); v3 *P = malloc(sizeof(v3) * car.nv);
  L = nrm((v3){0.35f, 0.75f, -0.55f});
  const v3 wc[5] = {{0, 0, 0}, {1.39f, 0.31f, -0.75f}, {1.39f, 0.31f, 0.75f}, {-1.165f, 0.31f, -0.75f}, {-1.165f, 0.31f, 0.75f}};
  float cx, cz, yaw, spin, steer, roll, bank, lift, pitch, cy, ex, ey, ez, tx, ty, tz, fov; int black, fi = 0;
  while (fscanf(fr, "%f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %f %d", &cx, &cz, &yaw, &spin, &steer, &roll, &bank, &lift, &pitch, &cy, &ex, &ey, &ez, &tx, &ty, &tz, &fov, &black) == 18) {
    for (int i = 0; i < W * H; i++) { Z[i] = 1e30f; M[i] = 0; img[3 * i] = 255; img[3 * i + 1] = 0; img[3 * i + 2] = 255; }
    // sky gradient left as flat light grey
    if (!black) {
      cam = (v3){ex, ey, ez}; v3 tg = {tx, ty, tz}; fw = nrm(sub(tg, cam)); rt = nrm(crs(fw, (v3){0, 1, 0})); up2 = crs(rt, fw);
      Fp = (W / 2.f) / tanf(fov * 3.14159265f / 360.f);
      float ys = yaw * 3.14159265f / 180.f, ca = cosf(ys), sa = sinf(ys);
      float sp = spin * 3.14159265f / 180.f, cs = cosf(sp), ss = sinf(sp);
      float st = steer * 3.14159265f / 180.f, cst = cosf(st), sst = sinf(st);
      float rl = roll * 3.14159265f / 180.f, cr = cosf(rl), sr = sinf(rl);
      float bk = bank * 3.14159265f / 180.f, cb = cosf(bk), sb = sinf(bk);
      float pt = pitch * 3.14159265f / 180.f, cpt = cosf(pt), spt = sinf(pt);
      for (int i = 0; i < car.nv; i++) {
        v3 p = car.V[i]; int g = car.G[i];
        if (g >= 1 && g <= 4) {
          v3 c = wc[g]; float x = p.x - c.x, y = p.y - c.y, z = p.z - c.z;
          float x2 = x * cs - y * ss, y2 = x * ss + y * cs; x = x2; y = y2;   // spin about axle
          if (g >= 3) { float x3 = x * cst + z * sst, z3 = -x * sst + z * cst; x = x3; z = z3; } // steer
          p = (v3){x + c.x, y + c.y, z + c.z};
        } else if (g == 0) {
          float y = p.y - 0.30f, z = p.z; p.y = y * cr - z * sr + 0.30f; p.z = y * sr + z * cr;   // body roll
        }
        if (g != 5) { float y = p.y, z = p.z; p.y = y * cb - z * sb + lift; p.z = y * sb + z * cb; }   // bank whole car (kerb)
        { float x = p.x, y = p.y; p.x = x * cpt - y * spt; p.y = x * spt + y * cpt; }   // pitch (nose down > 0)
        P[i] = (v3){p.x * ca + p.z * sa + cx, p.y + cy, -p.x * sa + p.z * ca + cz}; if (g == 5) P[i].y -= 1000.f;
      }
      curid = 1; draw(env.V, env.T, env.C, env.nt, 1);
      curid = 2; draw(P, car.T, car.C, car.nt, 0);
    } else { memset(img, 8, 3L * W * H); }
    char fn[512]; snprintf(fn, sizeof fn, "%s/f_%03d.ppm", od, fi++);
    FILE *o = fopen(fn, "wb"); fprintf(o, "P6\n%d %d\n255\n", W, H); fwrite(img, 3, W * H, o); fclose(o);
    snprintf(fn, sizeof fn, "%s/f_%03d.z", od, fi - 1); o = fopen(fn, "wb"); fwrite(Z, 4, W * H, o); fclose(o);
    snprintf(fn, sizeof fn, "%s/f_%03d.m", od, fi - 1); o = fopen(fn, "wb"); fwrite(M, 1, W * H, o); fclose(o);
  }
  fprintf(stderr, "%d frames\n", fi); return 0;
}
