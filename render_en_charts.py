#!/usr/bin/env python3
"""Render all 11 English PNG charts for the EN GitHub Pages showcase."""
import os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import fftconvolve

BASE = "/root/Elektrodynamika/02_Astronomie_a_Optika"
OUT_IMG = os.path.join(BASE, "gh-pages-site/assets/img")
os.makedirs(OUT_IMG, exist_ok=True)

plt.rcParams["figure.dpi"] = 110
plt.rcParams["font.sans-serif"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# ==============================================================================
# 1. GEOMETRY OF VICARIOUS HYPOTHESIS (geometrie_zastupna_hypoteza_en.png)
# ==============================================================================
fig, ax = plt.subplots(figsize=(8.2, 6.2))
u = np.linspace(0, 2 * np.pi, 400)
R = 1.0
c_s, c_e = 0.22, 0.14  # exaggerated for clarity
ax.plot(R * np.cos(u), R * np.sin(u), color="#1d3557", lw=2.2, label="Circular orbit (center C)")
ax.plot([-1.15, 1.15], [0, 0], color="#90a4ae", ls="--", lw=1.0)

# Sun at (-c_s, 0), Center at (0, 0), Equant at (+c_e, 0)
S_pt = np.array([-c_s, 0.0])
C_pt = np.array([0.0, 0.0])
E_pt = np.array([c_e, 0.0])
ang = np.radians(52)
M_pt = np.array([R * np.cos(ang), R * np.sin(ang)])

ax.plot([S_pt[0], M_pt[0]], [S_pt[1], M_pt[1]], color="#b5651d", lw=2.0, label="Line from Sun to Mars")
ax.plot([E_pt[0], M_pt[0]], [E_pt[1], M_pt[1]], color="#2e7d32", lw=2.0, ls="-.", label="Uniform rotation from Equant E")
ax.plot([C_pt[0], M_pt[0]], [C_pt[1], M_pt[1]], color="#78909c", lw=1.2, ls=":")

ax.scatter(*S_pt, s=180, color="gold", edgecolor="darkorange", lw=1.5, zorder=6)
ax.scatter(*C_pt, s=60, color="#1d3557", zorder=6)
ax.scatter(*E_pt, s=80, color="#2e7d32", marker="D", zorder=6)
ax.scatter(*M_pt, s=110, color="#c62828", zorder=7)

ax.text(S_pt[0] - 0.02, -0.14, "Sun", fontsize=11, fontweight="bold", color="#b5651d", ha="center")
ax.text(C_pt[0], -0.13, "Center C", fontsize=10, color="#1d3557", ha="center")
ax.text(E_pt[0] + 0.05, -0.14, "Equant E", fontsize=11, fontweight="bold", color="#2e7d32", ha="center")
ax.text(M_pt[0] + 0.07, M_pt[1] + 0.05, "Mars", fontsize=12, fontweight="bold", color="#c62828")
ax.text(-1.08, 0.06, "Perihelion", fontsize=10, color="#546e7a", ha="left")
ax.text(1.08, 0.06, "Aphelion", fontsize=10, color="#546e7a", ha="right")

ax.set_aspect("equal")
ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.12, 1.15)
ax.axis("off")
ax.set_title("Kepler's Vicarious Hypothesis (eccentricities exaggerated)\nOff-center circle + equant: matches longitudes, fails on distances", fontsize=12.5, fontweight="bold", color="#1d3557")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.04), ncol=3, frameon=False, fontsize=9.5)
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "geometrie_zastupna_hypoteza_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK geometrie_zastupna_hypoteza_en.png")

# ==============================================================================
# 2. NB 16 CHARTS (5 charts)
# ==============================================================================
sys.path.insert(0, os.path.join(BASE, "Kepler_a_Tycho"))
import kepler_data as kd

plt.rcParams["axes.grid"] = True
plt.rcParams["grid.alpha"] = 0.3
plt.rcParams["font.size"] = 12
plt.rcParams["axes.titlesize"] = 14

# --- 2a. mars_8min_srovnani_en.png ---
e_mars = 0.0934
M_deg = np.linspace(0, 360, 1441)
M_rad = np.radians(M_deg)
E_el = kd.res_keplerovu_rovnici(M_rad, e_mars)
nu_el = 2 * np.arctan2(np.sqrt(1 + e_mars) * np.sin(E_el / 2), np.sqrt(1 - e_mars) * np.cos(E_el / 2)) % (2 * np.pi)

def kruh_s_ekvantem(c_stred, c_ekvant):
    psi = M_rad + np.arcsin(c_ekvant * np.sin(M_rad))
    return np.arctan2(np.sin(psi), -c_stred + np.cos(psi)) % (2 * np.pi)

podil_stredu = 11_332 / 18_564
nu_vic = kruh_s_ekvantem(2 * e_mars * podil_stredu, 2 * e_mars * (1 - podil_stredu))
nu_bis = kruh_s_ekvantem(e_mars, e_mars)
chyba_vic_min = np.degrees((nu_vic - nu_el + np.pi) % (2 * np.pi) - np.pi) * 60
chyba_bis_min = np.degrees((nu_bis - nu_el + np.pi) % (2 * np.pi) - np.pi) * 60
max_vic, max_bis = np.max(np.abs(chyba_vic_min)), np.max(np.abs(chyba_bis_min))
i_bis = np.argmax(chyba_bis_min)
i_vic = np.argmax(np.abs(chyba_vic_min))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.6), gridspec_kw={"width_ratios": [1.1, 1.0]})
ax1.axhspan(-2, 2, color="#b0bec5", alpha=0.45, label="Tycho's measurement precision (±2′)")
ax1.plot(M_deg, chyba_vic_min, color="#d32f2f", lw=2.6, label="Vicarious hypothesis (center at 61% eccentricity)")
ax1.plot(M_deg, chyba_bis_min, color="#1976d2", lw=2.2, ls="--", label="Bisected eccentricity (center at 50%)")
ax1.annotate(f"Bisected eccentricity:\nup to {max_bis:.1f}′ in octants", xy=(M_deg[i_bis], chyba_bis_min[i_bis]),
             xytext=(M_deg[i_bis] + 40, 10.2), fontsize=12, fontweight="bold", color="#0d47a1",
             arrowprops=dict(arrowstyle="->", color="#0d47a1", lw=1.4))
ax1.annotate(f"Vicarious hypothesis:\nat most {max_vic:.1f}′", xy=(M_deg[i_vic], chyba_vic_min[i_vic]),
             xytext=(165, -10.5), fontsize=12, fontweight="bold", color="#b71c1c",
             arrowprops=dict(arrowstyle="->", color="#b71c1c", lw=1.4))
ax1.set_xlim(0, 360); ax1.set_ylim(-13, 13)
ax1.set_xticks([0, 45, 90, 135, 180, 225, 270, 315, 360])
ax1.set_xlabel("Mars mean anomaly M [°] (0° = perihelion)")
ax1.set_ylabel("Longitude error vs. true ellipse [′]")
ax1.set_title("The 8 arcminutes belong to bisected eccentricity", fontweight="bold")
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=1, fontsize=11.5)

ax2.axis("off")
ax2.set_title("Kepler's Five Productive Dead Ends", fontweight="bold")
ulicky = [
    ("1. Polygons (1595)", "Triangle between Saturn and Jupiter", "Search for order in orbital spacing", "#e3f2fd"),
    ("2. Platonic Solids (1596)", "5 regular solids nested between 6 orbits", "The book that brought him to Tycho", "#e8f5e9"),
    ("3. Magnetic Sun", "Solar sweeping force, speed ∝ 1/r", "Celestial physics & the Area Law", "#fff8e1"),
    ("4. Ovals & 'Chubby Orbit'", "Crescent of 858 instead of 429 parts", "Ruling out the oval left the ellipse", "#fce4ec"),
    ("5. Music of the Spheres (1619)", "Musical intervals from orbital speeds", "Same book yielded 3rd Law: T² ∝ a³", "#f3e5f5"),
]
for idx, (nazev, omyl, zisk, barva) in enumerate(ulicky):
    y_top = 0.98 - idx * 0.197
    ax2.add_patch(plt.Rectangle((0.0, y_top - 0.18), 1.0, 0.18, facecolor=barva, edgecolor="#90a4ae", lw=1, transform=ax2.transAxes))
    ax2.text(0.03, y_top - 0.04, nazev, fontsize=13, fontweight="bold", color="#0d47a1", transform=ax2.transAxes, va="center")
    ax2.text(0.03, y_top - 0.095, f"✗ {omyl}", fontsize=11.5, color="#b71c1c", transform=ax2.transAxes, va="center")
    ax2.text(0.03, y_top - 0.148, f"✓ {zisk}", fontsize=11.5, fontweight="bold", color="#1b5e20", transform=ax2.transAxes, va="center")
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "mars_8min_srovnani_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK mars_8min_srovnani_en.png")

# --- 2b. hudba_intervaly_en.png ---
def centy(pomer):
    return 1200.0 * np.log2(pomer)

INTERVALY = {
    "unison": (1, 1), "diesis": (25, 24), "semitone": (16, 15),
    "minor tone": (10, 9), "major tone": (9, 8), "minor third": (6, 5),
    "major third": (5, 4), "perfect fourth": (4, 3), "perfect fifth": (3, 2),
    "minor sixth": (8, 5), "major sixth": (5, 3), "octave": (2, 1),
    "ninth": (9, 4), "minor tenth": (12, 5), "major tenth": (5, 2), "twelfth": (3, 1),
}
PLANETY = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn"]
BARVY = ["#e65100", "#fbc02d", "#1976d2", "#d32f2f", "#8e24aa", "#2e7d32"]
E_MOD = np.array([0.2056, 0.0068, 0.0167, 0.0934, 0.0489, 0.0565])
T_ROK = np.array([0.2408, 0.6152, 1.0000, 1.8809, 11.862, 29.457])
KEPLER_POMER = {
    "Mercury": (12, 5), "Venus": (25, 24), "Earth": (16, 15),
    "Mars": (3, 2), "Jupiter": (6, 5), "Saturn": (5, 4),
}
n_stup_den = 360.0 / (T_ROK * 365.25)
fakt = 1.0 / (1.0 - E_MOD**2)**1.5
omega_p = n_stup_den * (1.0 + E_MOD)**2 * fakt * 60.0
omega_a = n_stup_den * (1.0 - E_MOD)**2 * fakt * 60.0
pomer = ((1.0 + E_MOD) / (1.0 - E_MOD))**2

def prava_anomalie(t_zlomek, e, start_v_afeliu=True):
    M = 2.0 * np.pi * np.asarray(t_zlomek, dtype=float)
    if start_v_afeliu: M = M + np.pi
    E = kd.res_keplerovu_rovnici(M, e)
    nu = 2.0 * np.arctan2(np.sqrt(1.0 + e) * np.sin(E / 2.0), np.sqrt(1.0 - e) * np.cos(E / 2.0))
    return np.unwrap(nu) if np.ndim(nu) > 0 else nu

def omega_relativni(t_zlomek, e):
    nu = prava_anomalie(t_zlomek, e)
    return (1.0 + e * np.cos(nu))**2 / (1.0 - e**2)**1.5

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.6))
t_obeh = np.linspace(0, 1, 600)
for i, pl in enumerate(PLANETY):
    w_pomer = omega_relativni(t_obeh, E_MOD[i]) / omega_relativni(0.0, E_MOD[i])
    ax1.plot(t_obeh, w_pomer, color=BARVY[i], lw=2.1, label=f"{pl} (e = {E_MOD[i]:.3f})")
    pk, qk = KEPLER_POMER[pl]
    ax1.axhline(pk / qk, color=BARVY[i], ls=":", lw=1.0, alpha=0.8)
ax1.set_xlabel("Time t / T (0 = aphelion, 0.5 = perihelion)")
ax1.set_ylabel("Angular speed ω / ω at aphelion")
ax1.set_title("Speedup at Perihelion\n(dotted = Kepler's musical interval)", fontweight="bold")
ax1.legend(loc="upper left", fontsize=11)

e_osa = np.linspace(0, 0.23, 400)
c_osa = centy(((1.0 + e_osa) / (1.0 - e_osa))**2)
ax2.plot(e_osa, c_osa, color="#263238", lw=2.0)
KEPLER_NAZVY = {(12, 5): "minor tenth 12:5", (25, 24): "diesis 25:24", (16, 15): "semitone 16:15",
                (3, 2): "fifth 3:2", (6, 5): "minor third 6:5", (5, 4): "major third 5:4"}
for _, (p, q) in INTERVALY.items():
    c_val = centy(p / q)
    if 50 <= c_val <= 1650:
        kepleruv = (p, q) in KEPLER_NAZVY
        ax2.axhline(c_val, color="#546e7a" if kepleruv else "#b0bec5", ls="--", lw=1.0 if kepleruv else 0.7)
        if kepleruv:
            posun_txt = -48 if (p, q) == (25, 24) else 12
            ax2.text(0.232, c_val + posun_txt, KEPLER_NAZVY[(p, q)], fontsize=11, ha="right", color="#37474f")
for i, pl in enumerate(PLANETY):
    c_pl = centy(pomer[i])
    ax2.scatter([E_MOD[i]], [c_pl], color=BARVY[i], s=65, zorder=5, edgecolor="k", lw=0.8)
    posun = {"Mercury": (-0.055, -150), "Venus": (0.004, 230), "Earth": (0.03, -60), "Mars": (0.012, -150),
             "Jupiter": (0.01, -170), "Saturn": (0.012, 90)}[pl]
    ax2.annotate(pl, xy=(E_MOD[i], c_pl), xytext=(E_MOD[i] + posun[0], c_pl + posun[1]),
                 fontsize=12, fontweight="bold", color=BARVY[i],
                 arrowprops=dict(arrowstyle="-", color=BARVY[i], lw=0.8))
ax2.set_xlim(0, 0.235); ax2.set_ylim(0, 1680)
ax2.set_xlabel("Orbital eccentricity e")
ax2.set_ylabel("Pitch span [cents]")
ax2.set_title("Eccentricity → Musical Interval\n(gray = all pure intervals in the dictionary)", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "hudba_intervaly_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK hudba_intervaly_en.png")

# --- 2c. zeme_mifa_en.png ---
FS = 22050
F_MI = 329.63
K_HZ = F_MI / omega_a[2]
f_stred_fyz = K_HZ * np.sqrt(omega_a * omega_p)
OKTAVY = np.round(np.log2(F_MI / f_stred_fyz)).astype(int)
OKTAVY[2] = 0

def frekvence_planety(idx_pl, t_sek, doba_obehu_s, vlastni_e=None):
    e_val = E_MOD[idx_pl] if vlastni_e is None else vlastni_e
    w_rel = omega_relativni(t_sek / doba_obehu_s, e_val)
    return K_HZ * w_rel * n_stup_den[idx_pl] * 60.0 * (2.0 ** OKTAVY[idx_pl])

def frekvence_zeme_kruznice(t_sek, doba_obehu_s, e_c):
    psi = np.pi + 2.0 * np.pi * t_sek / doba_obehu_s
    w_rel = (1.0 - e_c * np.cos(psi)) / (1.0 - 2.0 * e_c * np.cos(psi) + e_c**2)
    return K_HZ * w_rel * n_stup_den[2] * 60.0 * (2.0 ** OKTAVY[2])

F_FA = F_MI * 16.0 / 15.0
n_nota = int(0.45 * FS)
mezera_s = 0.18
t_zeme = np.arange(int(2.5 * FS)) / FS
f_zeme_kepler = frekvence_planety(2, t_zeme, 2.5, vlastni_e=0.0179)
f_zeme_tycho = frekvence_zeme_kruznice(t_zeme, 2.5, 0.03584)
c_kepler = centy(f_zeme_kepler.max() / f_zeme_kepler.min())
c_tycho = centy(f_zeme_tycho.max() / f_zeme_tycho.min())

fig, ax = plt.subplots(figsize=(15, 6.0))
t_noty_osa = np.arange(3 * n_nota) / FS
f_noty_osa = np.concatenate([np.full(n_nota, F_MI), np.full(n_nota, F_FA), np.full(n_nota, F_MI)])
pos1 = 3 * n_nota / FS + mezera_s
pos2 = pos1 + 2.5 + mezera_s
ax.plot(t_noty_osa, f_noty_osa, color="#7b1fa2", lw=3, label="1. Pure notes mi–fa–mi (16:15 = 112 cents)")
ax.plot(t_zeme + pos1, f_zeme_kepler, color="#1976d2", lw=3, label=f"2. Kepler's ellipse, e = 0.0179 → {c_kepler:.0f} cents")
ax.plot(t_zeme + pos2, f_zeme_tycho, color="#e65100", lw=2.6, ls="--", label=f"3. Tycho's circle without equant, e′ = 0.0358 → {c_tycho:.0f} cents")
ax.axhline(F_MI, color="#455a64", ls=":", lw=1.0)
ax.axhline(F_FA, color="#7b1fa2", ls=":", lw=1.0)
ax.text(0.05, F_MI - 4.0, "mi (E4 = 329.6 Hz)", fontsize=12, color="#37474f")
ax.text(0.05, F_FA + 1.5, "fa (F4 = 351.6 Hz)", fontsize=12, color="#7b1fa2")
ax.set_ylim(F_MI - 9, max(f_zeme_tycho.max(), F_FA) + 22)
ax.set_xlabel("Sample time [s]")
ax.set_ylabel("Frequency [Hz]")
ax.set_title("Earth sings mi–fa–mi in both models: bisecting eccentricity changed distances, not angular speeds", fontweight="bold")
ax.legend(loc="upper left", fontsize=12)
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "zeme_mifa_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK zeme_mifa_en.png")

# --- 2d. hudba_statistika_en.png ---
rng_mc = np.random.default_rng(1619)
centy_int = np.array([centy(p / q) for p, q in INTERVALY.values()])
def odchylka_od_nejblizsiho(c_pole):
    rozdily = c_pole[..., None] - centy_int
    idx = np.argmin(np.abs(rozdily), axis=-1)
    return np.take_along_axis(rozdily, idx[..., None], axis=-1)[..., 0]

N_MC = 100_000
nahodne_c = rng_mc.uniform(20.0, 1600.0, size=(N_MC, 6))
prumer_nahodne = np.mean(np.abs(odchylka_od_nejblizsiho(nahodne_c)), axis=1)
skutecna_odch_nejbl = np.mean(np.abs(odchylka_od_nejblizsiho(centy(pomer))))
p_hodnota_1 = np.mean(prumer_nahodne <= skutecna_odch_nejbl)
k_pokusu = np.arange(1, 7)
p_hodnota_k = 1.0 - (1.0 - p_hodnota_1) ** k_pokusu

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.4))
ax1.hist(prumer_nahodne, bins=60, density=True, color="#90caf9", edgecolor="#1e88e5", alpha=0.85, label="100,000 random systems")
ax1.axvline(skutecna_odch_nejbl, color="#2e7d32", lw=2.5,
            label=f"Real Solar System ({skutecna_odch_nejbl:.0f} c; {100*p_hodnota_1:.0f}% of random draws beat it)")
ax1.axvline(prumer_nahodne.mean(), color="#546e7a", lw=2.0, ls=":",
            label=f"Mean of random systems ({prumer_nahodne.mean():.0f} c)")
ax1.set_xlabel("Mean deviation from nearest pure interval [cents]")
ax1.set_ylabel("Probability density")
ax1.set_title("Is our Solar System special?", fontweight="bold")
ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), fontsize=11.5)

ax2.bar(k_pokusu, 100.0 * p_hodnota_k, color=["#64b5f6", "#42a5f5", "#1e88e5", "#d32f2f", "#b71c1c", "#880e4f"], edgecolor="k", width=0.6)
ax2.axhline(5.0, color="#2e7d32", ls=":", lw=1.5, label="Standard significance threshold (5%)")
for k, p_val in zip(k_pokusu, 100.0 * p_hodnota_k):
    ax2.text(k, p_val + 1.5, f"{p_val:.0f}%", ha="center", fontsize=12, fontweight="bold")
ax2.set_xticks(k_pokusu); ax2.set_ylim(0, 68)
ax2.set_xlabel("Number of quantities tested (r, T, v, ω …)")
ax2.set_ylabel("Chance of a 'harmonic' fluke [%]")
ax2.set_title("The Multiple-Testing Trap (p-hacking)", fontweight="bold")
ax2.legend(loc="upper left", fontsize=11.5)
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "hudba_statistika_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK hudba_statistika_en.png")

# --- 2e. hudba_rezonance_en.png ---
P_TRAP = np.array([1.510826, 2.421937, 4.049219, 6.101013, 9.207540, 12.352446, 18.772866])
PISMENA_TRAP = ["b", "c", "d", "e", "f", "g", "h"]
POMERY_TRAP = ["8:5", "5:3", "3:2", "3:2", "4:3", "3:2"]
F_TRAP_H = 130.81
f_trap = F_TRAP_H * (P_TRAP[-1] / P_TRAP)
DOBA_TRAP = 7.0
pomery_sousednich = P_TRAP[1:] / P_TRAP[:-1]
ciste_hodnoty = np.array([8/5, 5/3, 3/2, 3/2, 4/3, 3/2])
odchylky_trap_centy = centy(pomery_sousednich) - centy(ciste_hodnoty)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6.4))
x_pary = [f"{PISMENA_TRAP[i+1]}:{PISMENA_TRAP[i]}\n{POMERY_TRAP[i]}" for i in range(6)]
ax1.bar(range(6), odchylky_trap_centy, color="#26a69a", edgecolor="k", width=0.6)
ax1.axhline(0, color="k", lw=1.0)
for i, v in enumerate(odchylky_trap_centy):
    ax1.text(i, v + 0.6, f"+{v:.1f}", ha="center", fontsize=12, fontweight="bold")
ax1.set_xticks(range(6)); ax1.set_xticklabels(x_pary, fontsize=12)
ax1.set_ylim(0, 1.25 * odchylky_trap_centy.max())
ax1.set_ylabel("Deviation from pure ratio [cents]")
ax1.set_title(f"TRAPPIST-1: adjacent period ratios sit {odchylky_trap_centy.min():.0f}–{odchylky_trap_centy.max():.0f} cents\nabove exact ratios (all shifted the same way)", fontweight="bold")

for idx_od_konce, i in enumerate(reversed(range(7))):
    t_st = idx_od_konce * 0.7
    ax2.plot([t_st, DOBA_TRAP], [f_trap[i], f_trap[i]], lw=4)
    ax2.text(t_st - 0.08, f_trap[i], f"{PISMENA_TRAP[i]}  {f_trap[i]:.0f} Hz", ha="right", va="center", fontsize=12)
ax2.set_yscale("log")
ax2.set_yticks([150, 300, 600, 1200]); ax2.set_yticklabels(["150", "300", "600", "1200"])
ax2.minorticks_off()
ax2.set_xlim(-1.6, DOBA_TRAP); ax2.set_ylim(110, 2000)
ax2.set_xticks(range(0, 8))
ax2.set_xlabel("Sample time [s] (planets enter h → b)")
ax2.set_ylabel("Frequency [Hz], proportional to 1/P")
ax2.set_title("Seven-Voice Choral of TRAPPIST-1", fontweight="bold")
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "hudba_rezonance_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK hudba_rezonance_en.png")

# ==============================================================================
# 3. PINHOLE CAMERA MOON CHARTS (3 charts)
# ==============================================================================
plt.rcParams["axes.grid"] = False
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 12
MODRA, ORANZOVA = "#2a78d6", "#eb6834"
L_mm = 10_000
D_slunce = L_mm * np.tan(np.radians(0.5))
px = 0.1; pole = 160
x = np.arange(-pole / 2, pole / 2 + px, px)
X, Y = np.meshgrid(x, x)

def kotouc(prumer, x0=0.0, y0=0.0):
    return ((X - x0)**2 + (Y - y0)**2 <= (prumer / 2)**2).astype(float)

def otvor(prumer):
    r = prumer / 2; n = int(np.ceil(r / px)) + 1
    k = np.arange(-n, n + 1) * px; KX, KY = np.meshgrid(k, k)
    A = (KX**2 + KY**2 <= r**2).astype(float)
    return A / A.sum()

def obraz(zdroj, prumer_otvoru):
    return zdroj if prumer_otvoru <= px else fftconvolve(zdroj, otvor(prumer_otvoru), mode="same")

D_mesic = D_slunce
posun = 0.6 * D_slunce
zdroj_castecne = kotouc(D_slunce) * (1 - kotouc(D_mesic, x0=posun, y0=0.25 * posun))

fig, osy = plt.subplots(1, 4, figsize=(13, 3.6), constrained_layout=True)
for ax, a in zip(osy, [1, 5, 10, 20]):
    ax.imshow(obraz(zdroj_castecne, a), cmap="gray", vmin=0, vmax=1, extent=[x[0], x[-1], x[0], x[-1]], origin="lower")
    ax.add_patch(plt.Circle((0, 0), D_slunce / 2, fill=False, color=MODRA, lw=1, ls="--"))
    ax.add_patch(plt.Circle((posun, 0.25 * posun), D_mesic / 2, fill=False, color=ORANZOVA, lw=1, ls="--"))
    ax.set_title(f"{a} mm aperture")
    ax.set_xlim(-70, 70); ax.set_ylim(-70, 70); ax.set_xlabel("x [mm]")
osy[0].set_ylabel("y [mm]")
fig.suptitle("Partial solar eclipse on a screen 10 m behind the pinhole (dashed: true Sun and Moon outlines)")
plt.savefig(os.path.join(OUT_IMG, "komora_otvory_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK komora_otvory_en.png")

D_M = D_slunce
zdroj_slunce = kotouc(D_slunce); zdroj_mesic = 1 - kotouc(D_M)
stred = len(x) // 2; PRAH_OKO = 0.03

def sirka_svetla(profil, prah):
    i = np.where(profil > prah)[0]
    return (i[-1] - i[0]) * px

def sirka_tmy(profil, prah):
    tma = profil < prah
    if not tma[stred]: return 0.0
    i = j = stred
    while i > 0 and tma[i - 1]: i -= 1
    while j < len(profil) - 1 and tma[j + 1]: j += 1
    return (j - i) * px

def zmer(a, prah=PRAH_OKO):
    return sirka_svetla(obraz(zdroj_slunce, a)[stred], prah), sirka_tmy(obraz(zdroj_mesic, a)[stred], prah)

a = 10
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 3.6), sharey=True, constrained_layout=True)
for ax, zdroj, nazev in [(ax1, zdroj_slunce, "Sun (bright disk)"), (ax2, zdroj_mesic, "Moon (dark disk on bright background)")]:
    ax.plot(x, zdroj[stred], color="0.6", lw=1, label="Pinpoint hole (truth)")
    ax.plot(x, obraz(zdroj, a)[stred], color=MODRA, lw=2, label=f"{a} mm aperture")
    ax.axhline(PRAH_OKO, color="0.4", lw=0.8, ls=":")
    ax.axhline(0.5, color="0.4", lw=0.8, ls=":")
    ax.set_xlim(-60, 60); ax.set_xlabel("x [mm] (cross-section through center)"); ax.set_title(nazev)
    ax.spines[["top", "right"]].set_visible(False)
ax1.text(-58, 0.06, "3% threshold", fontsize=8, color="0.3")
ax1.text(-58, 0.53, "half brightness", fontsize=8, color="0.3")
ax1.set_ylabel("Relative brightness")
ax1.legend(loc="center", frameon=False, fontsize=8.5)
plt.savefig(os.path.join(OUT_IMG, "komora_profil_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK komora_profil_en.png")

otvory = np.arange(0, 26, 1.0)
mereni = np.array([zmer(a) for a in otvory])
pomer_sim = mereni[:, 1] / mereni[:, 0]
pomer_kepler = (D_M - otvory) / (D_slunce + otvory)
skutecny = D_M / D_slunce

fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(otvory / D_slunce, pomer_sim, "o", ms=5, color=MODRA, label="Simulation (dividers at 3% threshold)")
ax.plot(otvory / D_slunce, pomer_kepler, color=ORANZOVA, lw=2, label="Kepler: (D_M − a) / (D_S + a)")
ax.axhline(skutecny, color="0.5", lw=1, ls="--")
ax.text(0.2, skutecny + 0.01, "True ratio", fontsize=8.5, color="0.3")
ax.axhline(0.8 * skutecny, color="0.5", lw=1, ls=":")
ax.text(0.2, 0.8 * skutecny + 0.01, "Tycho: 'one-fifth smaller'", fontsize=8.5, color="0.3")
ax.set_xlabel("Aperture diameter / Solar image diameter   (a / D)")
ax.set_ylabel("Apparent Moon / Sun ratio")
ax.set_title("The wider the pinhole, the smaller the Moon appears")
ax.legend(frameon=False, loc="lower left")
ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "komora_petina_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK komora_petina_en.png")

# ==============================================================================
# 4. WALLENSTEIN HOROSCOPE CHARTS (2 charts)
# ==============================================================================
VH_DIR = os.path.join(BASE, "Kepler_Valdstejnuv_Horoskop")
sys.path.insert(0, VH_DIR)
import vh_data as V
import vh_sfera as S
import vh_kresba as K
K.styl()

R = V.REKTIFIKACE_1625
eps, phi = 23.5, 51.0
P = {k: V.delka(g, m, z) for k, (g, m, z, _, _) in V.POLOHY_1608.items()}

# --- 4a. valdstejn_cas_en.png ---
pr = pd.read_csv(os.path.join(VH_DIR, "data/de440_prubeh.csv"))
minuty = (pr.pravy_cas_h - 4) * 60
okno = (minuty >= 0) & (minuty <= 45)
fig, ax = plt.subplots(1, 2, figsize=(10.5, 3.8), sharex=True)
for a, sl, kepler, jm, z0, zn in ((ax[0], "mc", 248, "MC", 240, "♐"), (ax[1], "asc_51", 310, "Ascendant (51°)", 300, "♒")):
    a.plot(minuty[okno], pr[sl][okno] - z0, color=K.BARVY["de440"], label=f"{jm} from DE440")
    a.axhspan(kepler - 0.5 - z0, kepler + 0.5 - z0, color=K.BARVY["ctvrta"], alpha=0.3,
              label=f"Kepler {V.ve_znameni(kepler, False)} ± ½°")
    for xv, txt in ((21, "21"), (30, "30"), (36.5, "36½")):
        a.axvline(xv, color=K.BARVY["text2"], lw=0.8, ls="--")
        a.text(xv + 0.4, 0.03, txt, fontsize=8, color=K.BARVY["text2"], transform=a.get_xaxis_transform())
    a.set_xlim(0, 45)
    a.set_xlabel("Minutes past 4:00 PM (true solar time)")
    a.set_ylabel(f"{jm} [° in {zn}]")
    a.legend(fontsize=8.5, loc="upper left")
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "valdstejn_cas_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK valdstejn_cas_en.png")

# --- 4b. valdstejn_tri_schemata_en.png ---
armc_1625 = R["ar_slunce_radix"] + R["cas_oblouk"]
h1625 = S.hroty_regiomontanus(armc_1625, eps, phi)
osy_df = pd.read_csv(os.path.join(VH_DIR, "data/de440_osy.csv")).set_index("scenar")
pol_df = pd.read_csv(os.path.join(VH_DIR, "data/de440_polohy.csv"))
o = osy_df.loc["udany_51"]
de = pol_df[pol_df.scenar == "udany_51"].set_index("teleso")

hroty_1608 = {k: V.delka(g, 0, z) for k, (g, z) in V.HROTY_1608.items()}
p1608 = {k: v for k, v in P.items() if k != "Uzel ☋"}
p1625 = dict(p1608, **{"Měsíc": R["mesic"]})
pde = {t: de.loc[t, "delka"] for t in ["Slunce", "Měsíc", "Merkur", "Venuše", "Mars", "Jupiter", "Saturn"]}
pde["Uzel ☊"] = o.uzel_stredni
hde = {k: o[f"hrot_{k}"] for k in range(1, 13)}
for p_dict in (p1608, p1625, pde):
    p_dict["Uzel ☋"] = (p_dict["Uzel ☊"] + 180) % 360

fig, ax = plt.subplots(1, 3, figsize=(15.5, 5.6))
K.ctvercovy_horoskop(ax[0], hroty_1608, p1608, "Kepler 1608", "Sep 14, 1583 (Jul.)\n4:30 PM stated\n(computed ~4:21 PM)\nlatitude 51°", K.BARVY["kepler"])
K.ctvercovy_horoskop(ax[1], h1625, p1625, "Kepler 1625 (reconstructed)", "Revision:\n4:36½ PM\nlatitude 51°", K.BARVY["treti"])
K.ctvercovy_horoskop(ax[2], hde, pde, "DE440: 4:30 PM true solar time", "Heřmanice\n4:30 PM true solar\n(16:22 mean time)\nlatitude 51°", K.BARVY["de440"], minuty_hrotu=False)
plt.tight_layout()
plt.savefig(os.path.join(OUT_IMG, "valdstejn_tri_schemata_en.png"), bbox_inches="tight")
plt.close(fig)
print("OK valdstejn_tri_schemata_en.png")
print("ALL 11 ENGLISH CHARTS RENDERED!")
