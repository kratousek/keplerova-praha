#!/usr/bin/env python3
import os, subprocess, time
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
from matplotlib import animation
import imageio_ffmpeg

plt.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

KT_DIR = "/root/Elektrodynamika/02_Astronomie_a_Optika/Kepler_a_Tycho"
OUT_VID = "/root/Elektrodynamika/02_Astronomie_a_Optika/gh-pages-site/assets/video"
OUT_IMG = "/root/Elektrodynamika/02_Astronomie_a_Optika/gh-pages-site/assets/img"
os.makedirs(OUT_VID, exist_ok=True)
os.makedirs(OUT_IMG, exist_ok=True)

# 0. Extract Czech poster frame at t=26s from existing CZ Mars video
ff = imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([
    ff, "-y", "-ss", "26",
    "-i", os.path.join(KT_DIR, "videa/preclik_marsu_1580_1596.mp4"),
    "-frames:v", "1",
    os.path.join(OUT_IMG, "preclik_poster_cs.png")
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Extracted preclik_poster_cs.png", flush=True)

# ==============================================================================
# 1. ENGLISH MARS PRETZEL ANIMATION (1580-1596)
# ==============================================================================
t0 = time.time()
ZNAMENI = [
    ("♈", "Aries",         0),
    ("♉", "Taurus",       30),
    ("♊", "Gemini",       60),
    ("♋", "Cancer",       90),
    ("♌", "Leo",         120),
    ("♍", "Virgo",       150),
    ("♎", "Libra",       180),
    ("♏", "Scorpius",    210),
    ("♐", "Sagittarius", 240),
    ("♑", "Capricornus", 270),
    ("♒", "Aquarius",    300),
    ("♓", "Pisces",      330),
]

def format_zodiac_en(lon_deg):
    lon = lon_deg % 360.0
    idx = int(lon // 30)
    rem = lon - idx * 30
    deg = int(rem)
    mins = int(round((rem - deg) * 60))
    if mins == 60:
        deg += 1
        mins = 0
    sym, en, _ = ZNAMENI[idx]
    return f"{deg:02d}°{mins:02d}' {sym} ({en})"

def draw_zodiac_ring_en(ax, r_in, r_out, fontsize=8):
    colors = ['#ffebee', '#e8f5e9', '#fff8e1', '#e3f2fd'] * 3
    for i, (sym, en, lon0) in enumerate(ZNAMENI):
        w = Wedge((0, 0), r_out, lon0, lon0 + 30, width=r_out - r_in,
                  facecolor=colors[i], edgecolor='#78909c', lw=0.8, alpha=0.75, zorder=1)
        ax.add_patch(w)
        ang = np.radians(lon0 + 15)
        r_mid = 0.5 * (r_in + r_out)
        ax.text(r_mid * np.cos(ang), r_mid * np.sin(ang), f"{sym}\n{en}",
                ha='center', va='center', fontsize=fontsize, fontweight='bold', color='#263238', zorder=2)

eps = np.radians(23.525)
def eq_to_ecl(ra_deg, dec_deg):
    ra = np.radians(ra_deg)
    dec = np.radians(dec_deg)
    sin_beta = np.sin(dec) * np.cos(eps) - np.cos(dec) * np.sin(eps) * np.sin(ra)
    beta = np.arcsin(np.clip(sin_beta, -1, 1))
    y = np.sin(ra) * np.cos(eps) + np.tan(dec) * np.sin(eps)
    x = np.cos(ra)
    lam = np.degrees(np.arctan2(y, x)) % 360.0
    return lam, np.degrees(beta)

df_efem = pd.read_csv(os.path.join(KT_DIR, "Skutecna_Data/data/efemerida_1580_1601.csv"), comment="#")
df_efem["lambda_deg"], df_efem["beta_deg"] = eq_to_ecl(df_efem["mars_ra_h"].values * 15.0, df_efem["mars_dec"].values)

FPS_PR, DELKA_PR = 25, 32
rok_e = 1 + (df_efem["jd_tt"].values - 1721423.5) / 365.25
v = (rok_e >= 1580.6) & (rok_e <= 1596.2)
rok_e = rok_e[v]
lam_m = np.radians(df_efem["lambda_deg"].values[v])
bet_m = np.radians(df_efem["beta_deg"].values[v])
d_m = df_efem["mars_vzd_au"].values[v] * np.cos(bet_m)
lam_s, _ = eq_to_ecl(df_efem["slunce_ra_h"].values[v] * 15.0, df_efem["slunce_dec"].values[v])
lam_s = np.radians(lam_s)
r_s = 1.00014 - 0.01671 * np.cos(lam_s - np.radians(276.0))
geo = np.c_[d_m * np.cos(lam_m), d_m * np.sin(lam_m)]
slunce_geo = np.c_[r_s * np.cos(lam_s), r_s * np.sin(lam_s)]
zeme = -slunce_geo
mars = geo + zeme
lam_geo = np.degrees(np.unwrap(lam_m))
zpet = np.gradient(lam_geo) < 0
elong = (np.degrees(lam_m - lam_s) + 180) % 360 - 180
i_opoz = np.where(np.abs(np.diff(np.sign(elong))) > 0)[0]
i_opoz = i_opoz[np.abs(elong[i_opoz]) > 90]
snimky = np.linspace(0, len(rok_e) - 1, FPS_PR * DELKA_PR).astype(int)
obeh_m = rok_e <= rok_e[0] + 1.9

fig_pr, (ax_h, ax_g) = plt.subplots(1, 2, figsize=(14, 7.2), dpi=100, gridspec_kw={'width_ratios': [1, 1.15]})
fig_pr.subplots_adjust(left=0.01, right=0.99, top=0.9, bottom=0.08, wspace=0.04)
info_pr = fig_pr.text(0.5, 0.015, "", fontsize=10.5, ha="center", va="bottom", fontweight="bold")

def snimek_pr(sn):
    fr = snimky[sn]
    for ax in (ax_h, ax_g):
        ax.cla(); ax.set_aspect('equal'); ax.axis('off')
    z, m, g, s = zeme[fr], mars[fr], geo[fr], slunce_geo[fr]
    barva_g = '#d50000' if zpet[fr] else '#2e7d32'
    u = np.linspace(0, 2 * np.pi, 300)
    # Left: heliocentric
    ax_h.plot(np.cos(u), np.sin(u), color='#1565c0', lw=0.8, alpha=0.5)
    ax_h.plot(mars[obeh_m, 0], mars[obeh_m, 1], color='#b71c1c', lw=0.8, alpha=0.5)
    ax_h.plot(0, 0, 'o', color='gold', ms=16, mec='darkorange', zorder=5)
    st = slice(max(fr - 90, 0), fr + 1)
    ax_h.plot(zeme[st, 0], zeme[st, 1], color='#1565c0', lw=3, alpha=0.6)
    ax_h.plot(mars[st, 0], mars[st, 1], color='#b71c1c', lw=3, alpha=0.6)
    ax_h.annotate("", m, z, arrowprops=dict(arrowstyle='-|>', color=barva_g, lw=2.2, mutation_scale=16), zorder=6)
    ax_h.plot(*z, 'o', color='#1565c0', ms=10, zorder=7)
    ax_h.plot(*m, 'o', color='#b71c1c', ms=9, zorder=7)
    ax_h.text(z[0] * 1.17, z[1] * 1.17, "Earth", fontsize=9, color='#1565c0', ha='center', va='center')
    ax_h.text(m[0] * 1.1 + 0.05 * np.sign(m[0]), m[1] * 1.1, "Mars", fontsize=9, color='#b71c1c', ha='center', va='center')
    ax_h.set_xlim(-1.9, 1.9); ax_h.set_ylim(-1.9, 1.9)
    ax_h.set_title("How it really is: Sun at the center (heliocentric)\narrow = line of sight from Earth to Mars", fontsize=11, fontweight='bold')
    # Right: geocentric pretzel
    draw_zodiac_ring_en(ax_g, 2.65, 3.15, fontsize=8)
    ax_g.plot(1.0 * np.cos(u), 1.0 * np.sin(u), ':', color='darkorange', lw=1.2)
    ax_g.plot(geo[:fr + 1, 0], geo[:fr + 1, 1], color='#b71c1c', lw=1.1, alpha=0.85)
    zp = np.where(zpet[:fr + 1], 1.0, np.nan)
    ax_g.plot(geo[:fr + 1, 0] * zp, geo[:fr + 1, 1] * zp, color='#d50000', lw=2.6, alpha=0.9)
    for i in i_opoz[i_opoz <= fr]:
        dd = np.hypot(*geo[i]); xo, yo = geo[i] * (dd + 0.32) / dd
        ax_g.text(xo, yo, f"{int(rok_e[i])}", fontsize=8, fontweight='bold', color='#0d47a1',
                  ha='center', va='center', bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='#90caf9', alpha=0.85), zorder=8)
    ax_g.plot([0, s[0]], [0, s[1]], '-', color='darkorange', lw=1, alpha=0.7)
    ax_g.plot(*s, 'o', color='gold', ms=13, mec='darkorange', zorder=7)
    ax_g.annotate("", g, (0, 0), arrowprops=dict(arrowstyle='-|>', color=barva_g, lw=2.2, mutation_scale=16), zorder=6)
    ax_g.plot(0, 0, 'o', color='#1565c0', ms=11, zorder=7)
    ax_g.plot(*g, 'o', color='#b71c1c', ms=9, zorder=7)
    ax_g.set_xlim(-3.25, 3.25); ax_g.set_ylim(-3.25, 3.25)
    ax_g.set_title("How we see it: Earth at the center (geocentric)\nthe same arrow draws Kepler's pretzel; Sun orbits on dotted circle", fontsize=11, fontweight='bold')
    rok = int(rok_e[fr]); mesic = int((rok_e[fr] - rok) * 12) + 1
    stav = "RETROGRADE motion – Earth overtaking Mars (near opposition)" if zpet[fr] else "direct (eastward) motion along the zodiac"
    info_pr.set_text(f"{mesic:02d}/{rok}    Mars in {format_zodiac_en(lam_geo[fr])}    |    {stav}")
    info_pr.set_color(barva_g)

anim_pr = animation.FuncAnimation(fig_pr, snimek_pr, frames=len(snimky), interval=1000 / FPS_PR)
mars_en_mp4 = os.path.join(OUT_VID, "preclik_marsu_1580_1596_en.mp4")
anim_pr.save(mars_en_mp4, writer=animation.FFMpegWriter(fps=FPS_PR, bitrate=2000))
plt.close(fig_pr)
print(f"Rendered {mars_en_mp4} in {time.time() - t0:.1f}s", flush=True)

subprocess.run([
    ff, "-y", "-ss", "26",
    "-i", mars_en_mp4,
    "-frames:v", "1",
    os.path.join(OUT_IMG, "preclik_poster_en.png")
], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("Extracted preclik_poster_en.png", flush=True)

# ==============================================================================
# 2. ENGLISH 2:1 ORBITAL RESONANCE ANIMATION
# ==============================================================================
t1 = time.time()
GM_SLUNCE = 4.0 * np.pi**2
M1, M2 = 1e-5, 1e-3
A1, E1 = 1.0, 0.15
A2 = 2.0**(2 / 3) * A1
UHEL2_0 = 20.0
MU_R = GM_SLUNCE * (1 + np.array([M1, M2]))

def simulace_rezonance(doba=120.0, dt=0.002, ukladat_kazdy=5):
    u0 = np.radians(UHEL2_0)
    r = np.array([[A1 * (1 - E1), 0.0], [A2 * np.cos(u0), A2 * np.sin(u0)]])
    v = np.array([[0.0, np.sqrt(MU_R[0] * (1 + E1) / (A1 * (1 - E1)))],
                  np.sqrt(MU_R[1] / A2) * np.array([-np.sin(u0), np.cos(u0)])])
    m = np.array([M1, M2])
    def zrychleni2(r):
        rr = np.linalg.norm(r, axis=1)
        a = -MU_R[:, None] * r / rr[:, None]**3
        d = r[1] - r[0]; f = GM_SLUNCE * d / np.linalg.norm(d)**3
        a[0] += M2 * f; a[1] -= M1 * f
        a -= GM_SLUNCE * (m[::-1, None] * r[::-1] / rr[::-1, None]**3)
        return a, f
    casy, R, V, F = [], [], [], []
    a, f = zrychleni2(r)
    for s in range(int(doba / dt)):
        v += 0.5 * dt * a; r += dt * v; a, f = zrychleni2(r); v += 0.5 * dt * a
        if s % ukladat_kazdy == 0:
            casy.append(s * dt); R.append(r.copy()); V.append(v.copy()); F.append(f.copy())
    return np.array(casy), np.array(R), np.array(V), np.array(F)

def elementy_2d(dr, dv, mu=GM_SLUNCE):
    x, y = dr[:, 0], dr[:, 1]; vx, vy = dv[:, 0], dv[:, 1]
    rr = np.hypot(x, y); h = x * vy - y * vx
    a = 1 / (2 / rr - (vx**2 + vy**2) / mu)
    ex, ey = vy * h / mu - x / rr, -vx * h / mu - y / rr
    e = np.hypot(ex, ey); w = np.arctan2(ey, ex)
    nu = np.arctan2(y, x) - w
    Ea = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
    return a, e, w, w + Ea - e * np.sin(Ea)

cas_r, R_r, V_r, F_r = simulace_rezonance()
a1_r, e1_r, w1_r, l1_r = elementy_2d(R_r[:, 0], V_r[:, 0], MU_R[0])
a2_r, e2_r, w2_r, l2_r = elementy_2d(R_r[:, 1], V_r[:, 1], MU_R[1])
phi1_r = (np.degrees(2 * l2_r - l1_r - w1_r) + 180) % 360 - 180
theta_r = np.arctan2(R_r[:, :, 1], R_r[:, :, 0])
rozdil = (np.degrees(theta_r[:, 0] - theta_r[:, 1]) + 180) % 360 - 180
i_konj = np.where((rozdil[:-1] < 0) & (rozdil[1:] >= 0))[0] + 1
d_r = np.linalg.norm(R_r[:, 1] - R_r[:, 0], axis=1)
sila_rel = np.linalg.norm(F_r, axis=1) / np.max(np.linalg.norm(F_r, axis=1))
stoceni_r = np.degrees(np.unwrap(w1_r) - w1_r[0])

# Conjunctions relative to perihelion 1
u_konj_rel = theta_r[i_konj, 0] - w1_r[i_konj]
r_konj = np.linalg.norm(R_r[i_konj, 0], axis=1)
xk_rel, yk_rel = r_konj * np.cos(u_konj_rel), r_konj * np.sin(u_konj_rel)
barvy_konj = plt.cm.viridis(np.linspace(0, 1, len(i_konj)))

jeden_obeh1 = cas_r <= 1.05
jeden_obeh2 = cas_r <= 2.05

FPS, DELKA_S = 25, 14
N_SN = FPS * DELKA_S
idx_rychly = np.linspace(0, int(np.searchsorted(cas_r, 8.0)), N_SN).astype(int)
idx_pomaly = np.linspace(0, len(cas_r) - 1, N_SN).astype(int)

fig_r = plt.figure(figsize=(12, 5.4), dpi=100)
gs = fig_r.add_gridspec(2, 2, width_ratios=[1.15, 1.0], hspace=0.45, wspace=0.18, left=0.04, right=0.97, top=0.91, bottom=0.10)
ax_s = fig_r.add_subplot(gs[:, 0])
ax_k = fig_r.add_subplot(gs[0, 1])
ax_f = fig_r.add_subplot(gs[1, 1])

def snimek_rez_en(sn):
    i = idx_rychly[sn]; j = idx_pomaly[sn]
    ax_s.cla(); ax_k.cla(); ax_f.cla()
    p1, p2 = R_r[i, 0], R_r[i, 1]
    ax_s.plot(R_r[jeden_obeh1, 0, 0], R_r[jeden_obeh1, 0, 1], color="tab:blue", lw=0.9, alpha=0.5)
    ax_s.plot(R_r[jeden_obeh2, 1, 0], R_r[jeden_obeh2, 1, 1], color="tab:red", lw=0.9, alpha=0.5)
    ax_s.plot(0, 0, "o", color="gold", ms=12, mec="darkorange", zorder=5)
    ax_s.plot([0, 1.2 * A1 * (1 - E1)], [0, 0], "--", color="tab:green", lw=1.0, alpha=0.7)
    delka = 0.15 + 0.65 * sila_rel[i]
    smer = F_r[i] / np.linalg.norm(F_r[i])
    for p, zn in [(p1, 1), (p2, -1)]:
        ax_s.annotate("", p + zn * delka * smer, p, arrowprops=dict(arrowstyle="-|>", color="tab:purple", lw=2, mutation_scale=14))
    pred = i_konj[i_konj <= i]
    if len(pred):
        ax_s.scatter(R_r[pred, 0, 0], R_r[pred, 0, 1], c=barvy_konj[:len(pred)], s=45, edgecolors="k", zorder=6)
    ax_s.plot(*p1, "o", color="tab:blue", ms=9, zorder=7); ax_s.plot(*p2, "o", color="tab:red", ms=11, zorder=7)
    ax_s.text(p1[0], p1[1] + 0.16, "asteroid", fontsize=8, color="tab:blue", ha="center", zorder=8)
    ax_s.text(p2[0], p2[1] + 0.18, "“Jupiter”", fontsize=8, color="tab:red", ha="center", zorder=8)
    ax_s.set_aspect("equal"); ax_s.set_xlim(-2.1, 2.1); ax_s.set_ylim(-2.1, 2.1); ax_s.set_xticks([]); ax_s.set_yticks([]); ax_s.grid(False)
    ax_s.set_title(f"Fast time: t = {cas_r[i]:4.2f} yr   distance {d_r[i]:.2f} AU, force {sila_rel[i]:.2f}× max\n"
                   "arrows = mutual gravity (action = reaction), dots = past conjunctions", fontsize=9)
    # Top right
    ax_k.plot(R_r[jeden_obeh1, 0, 0], R_r[jeden_obeh1, 0, 1], color="tab:blue", lw=0.8, alpha=0.5)
    ax_k.plot(R_r[jeden_obeh2, 1, 0], R_r[jeden_obeh2, 1, 1], color="tab:red", lw=0.8, alpha=0.5)
    ax_k.plot(0, 0, "o", color="gold", ms=8, mec="darkorange", zorder=5)
    ax_k.plot([0, 1.3 * A1 * (1 - E1)], [0, 0], "--", color="tab:green", lw=1.2)
    ax_k.plot(A1 * (1 - E1), 0, "D", color="tab:green", ms=5, zorder=5)
    ax_k.text(1.35 * A1 * (1 - E1), 0.0, "perihelion 1", fontsize=7.5, color="tab:green", va="center")
    predj = i_konj[i_konj <= j]
    if len(predj):
        ax_k.scatter(xk_rel[:len(predj)], yk_rel[:len(predj)], c=barvy_konj[:len(predj)], s=28, edgecolors="k", linewidths=0.5, zorder=6)
        ax_k.plot(xk_rel[len(predj) - 1], yk_rel[len(predj) - 1], "o", ms=12, mfc="none", mec="k", zorder=7)
    ax_k.set_aspect("equal"); ax_k.set_xlim(-1.5, 1.9); ax_k.set_ylim(-1.15, 1.15); ax_k.set_xticks([]); ax_k.set_yticks([]); ax_k.grid(False)
    ax_k.set_title(f"Slow time: t = {cas_r[j]:5.1f} yr, {len(predj)} conjunctions – rocking around perihelion 1\n"
                   f"(frame rotating with perihelion; rotated by {stoceni_r[j]:5.0f}° so far)", fontsize=8.5)
    # Bottom right
    ax_f.axhline(2 * UHEL2_0, color="0.5", lw=1.2, ls="--")
    ax_f.text(cas_r[-1] * 0.99, 2 * UHEL2_0 + 8, "without mutual gravity: φ₁ = 40° forever", fontsize=7.5, color="0.4", ha="right", va="bottom")
    ax_f.plot(cas_r, phi1_r, color="0.85", lw=1)
    ax_f.plot(cas_r[:j + 1], phi1_r[:j + 1], color="tab:blue", lw=1.5)
    if len(predj):
        ax_f.scatter(cas_r[predj], phi1_r[predj], c=barvy_konj[:len(predj)], s=22, edgecolors="k", linewidths=0.5, zorder=5)
    ax_f.plot(cas_r[j], phi1_r[j], "o", color="k", ms=5)
    ax_f.axhline(0, color="k", lw=0.8, ls=":")
    ax_f.set_ylim(-180, 180); ax_f.set_yticks([-180, -90, 0, 90, 180]); ax_f.set_xlim(0, cas_r[-1])
    ax_f.set_xlabel("time [years]", fontsize=8); ax_f.set_ylabel("φ₁ = 2λ₂ − λ₁ − ϖ₁ [°]", fontsize=8); ax_f.tick_params(labelsize=8)
    ax_f.set_title("With gravity, the resonant angle librates around 0° (conjunctions near perihelion 1)", fontsize=9)

anim_r = animation.FuncAnimation(fig_r, snimek_rez_en, frames=N_SN, interval=1000 / FPS)
rez_en_mp4 = os.path.join(OUT_VID, "rezonance_2_1_librace_en.mp4")
anim_r.save(rez_en_mp4, writer=animation.FFMpegWriter(fps=FPS, bitrate=1800))
plt.close(fig_r)
print(f"Rendered {rez_en_mp4} in {time.time() - t1:.1f}s", flush=True)
