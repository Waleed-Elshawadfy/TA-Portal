"""
make_animations.py - render the short course animations to MP4.

    python _tools/make_animations.py            # from the project root
    python _tools/make_animations.py rc         # only one of them: rc | phasor

Needs: numpy, matplotlib and ffmpeg on your PATH.  Each animation is a plain
matplotlib FuncAnimation, so changing a parameter (R, C, frequency, ...) and
re-running is all it takes.  For fancier math animations look at Manim
(https://www.manim.community) - drop the resulting .mp4 next to the page that
embeds it and use  {{< video my-video.mp4 >}}.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FFMpegWriter, FuncAnimation

ROOT = Path(__file__).resolve().parent.parent
C201 = ROOT / "2026-2027/fall/ece201-circuit-analysis/animations"
C210 = ROOT / "2026-2027/fall/mec210-electrical-fundamentals/animations"

BG, GRID, TXT = "#0c1626", "#24395a", "#dbe6f5"
TEAL, AMBER, BLUE, PINK = "#5eead4", "#fbbf24", "#7aa7ff", "#f472b6"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": TXT, "xtick.color": TXT, "ytick.color": TXT,
    "text.color": TXT, "grid.color": GRID, "axes.grid": True, "font.size": 12,
    "axes.spines.top": False, "axes.spines.right": False,
})


def render(fig, update, frames, path, fps=24):
    anim = FuncAnimation(fig, update, frames=frames, blit=False)
    writer = FFMpegWriter(fps=fps, codec="libx264",
                          extra_args=["-pix_fmt", "yuv420p", "-crf", "24", "-movflags", "+faststart"])
    path.parent.mkdir(parents=True, exist_ok=True)
    anim.save(str(path), writer=writer, dpi=100)
    plt.close(fig)
    print("wrote", path.relative_to(ROOT), f"({path.stat().st_size / 1e6:.2f} MB)")


# ---------------------------------------------------------------- RC charging
def rc_charging(Vs=5.0, R=10e3, C=100e-9):
    tau = R * C
    T = 5 * tau
    t = np.linspace(0, T, 600)
    v = Vs * (1 - np.exp(-t / tau))
    i = Vs / R * np.exp(-t / tau) * 1e3          # mA
    tm = t * 1e3                                  # ms

    fig, (a1, a2) = plt.subplots(2, 1, figsize=(10, 5.6), sharex=True, gridspec_kw={"hspace": 0.12})
    fig.subplots_adjust(left=0.09, right=0.97, top=0.9, bottom=0.11)
    fig.suptitle(r"RC step response:  $v_C(t)=V_s\,(1-e^{-t/\tau})$,   $\tau = RC = 1\,\mathrm{ms}$",
                 fontsize=14, y=0.97)
    a1.set_ylim(0, Vs * 1.15)
    a2.set_ylim(0, Vs / R * 1e3 * 1.15)
    a2.set_xlim(0, tm[-1])
    a1.set_ylabel(r"$v_C$ (V)")
    a2.set_ylabel(r"$i$ (mA)")
    a2.set_xlabel("t (ms)")
    a1.axhline(Vs, color=AMBER, ls="--", lw=1.4)
    a1.text(0.04, Vs * 1.03, r"$V_s$", color=AMBER, ha="left", va="bottom")
    a1.plot([0, tm[len(tm) // 5 * 0] + tau * 1e3], [0, Vs], color=BLUE, ls=":", lw=1.4)  # initial tangent
    a1.text(1.25, Vs * 0.12, "initial slope reaches $V_s$ at $t=\\tau$", color=BLUE, fontsize=11)
    for k in range(1, 6):
        for ax in (a1, a2):
            ax.axvline(k * tau * 1e3, color=GRID, lw=1)
        a1.text(k * tau * 1e3, Vs * 1.06, rf"{k}$\tau$", ha="center", color=TXT, fontsize=11)
    (l1,) = a1.plot([], [], color=TEAL, lw=3)
    (d1,) = a1.plot([], [], "o", color=TEAL, ms=9)
    (l2,) = a2.plot([], [], color=PINK, lw=3)
    (d2,) = a2.plot([], [], "o", color=PINK, ms=9)
    read = a1.text(0.985, 0.2, "", transform=a1.transAxes, ha="right", fontsize=13, family="monospace")

    n_move, n_hold = 150, 36

    def update(f):
        k = min(int(len(t) * min(f, n_move) / n_move), len(t) - 1)
        k = max(k, 1)
        l1.set_data(tm[:k], v[:k]); d1.set_data([tm[k - 1]], [v[k - 1]])
        l2.set_data(tm[:k], i[:k]); d2.set_data([tm[k - 1]], [i[k - 1]])
        read.set_text(f"t = {t[k-1]/tau:4.2f} \u03c4\nv_C = {v[k-1]:4.2f} V  ({100*v[k-1]/Vs:4.1f} %)\ni   = {i[k-1]:4.2f} mA")
        return l1, d1, l2, d2

    render(fig, update, n_move + n_hold, C201 / "rc-charging.mp4")


# --------------------------------------------------------------------- phasor
def phasor(Vm=1.0, Im=0.8, phi_deg=30.0):
    phi = np.radians(phi_deg)
    wt = np.linspace(0, 4 * np.pi, 800)

    fig = plt.figure(figsize=(10, 4.8))
    fig.suptitle(r"Phasors rotate, sinusoids are their projections:  $v=V_m\sin\omega t$,  $i=I_m\sin(\omega t-\varphi)$",
                 fontsize=13, y=0.97)
    ax = fig.add_axes([0.04, 0.12, 0.34, 0.74])
    wv = fig.add_axes([0.46, 0.15, 0.5, 0.71])
    ax.set_aspect("equal"); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25)
    ax.set_xticks([]); ax.set_yticks([]); ax.grid(False)
    for s in ax.spines.values(): s.set_visible(False)
    ax.axhline(0, color=GRID); ax.axvline(0, color=GRID)
    ax.add_patch(plt.Circle((0, 0), Vm, fill=False, ec=GRID))
    ax.text(1.2, -0.12, "Re", color=TXT, ha="right"); ax.text(0.05, 1.18, "Im", color=TXT)
    wv.set_xlim(0, wt[-1]); wv.set_ylim(-1.25, 1.25)
    wv.axhline(0, color=GRID)
    wv.set_xticks([0, np.pi, 2 * np.pi, 3 * np.pi, 4 * np.pi])
    wv.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$"])
    wv.set_xlabel(r"$\omega t$ (rad)"); wv.set_yticks([])
    wv.spines["left"].set_visible(False)
    arc_a = np.linspace(0, phi, 30)
    ax.plot(0.35 * np.cos(arc_a - phi), 0.35 * np.sin(arc_a - phi), color=AMBER, lw=1.5)
    ax.text(0.42, -0.06, r"$\varphi=30^\circ$", color=AMBER, fontsize=12)

    (pv,) = ax.plot([], [], color=TEAL, lw=4, solid_capstyle="round")
    (pi_,) = ax.plot([], [], color=PINK, lw=4, solid_capstyle="round")
    (tv,) = ax.plot([], [], "o", color=TEAL, ms=9)
    (ti,) = ax.plot([], [], "o", color=PINK, ms=9)
    ax.text(-1.2, 1.12, r"$\mathbf{V}$", color=TEAL, fontsize=15)
    ax.text(-0.85, 1.12, r"$\mathbf{I}$  (lags)", color=PINK, fontsize=15)
    (wv_v,) = wv.plot([], [], color=TEAL, lw=3)
    (wv_i,) = wv.plot([], [], color=PINK, lw=3)
    (hv,) = wv.plot([], [], "o", color=TEAL, ms=9)
    (hi,) = wv.plot([], [], "o", color=PINK, ms=9)
    (lk1,) = fig.add_artist(plt.Line2D([], [], color=TEAL, ls=":", lw=1.2)),
    (lk2,) = fig.add_artist(plt.Line2D([], [], color=PINK, ls=":", lw=1.2)),

    frames = 144

    def update(f):
        a = 4 * np.pi * f / frames
        va, ia = a, a - phi
        vx, vy = Vm * np.cos(va), Vm * np.sin(va)
        ix, iy = Im * np.cos(ia), Im * np.sin(ia)
        pv.set_data([0, vx], [0, vy]); tv.set_data([vx], [vy])
        pi_.set_data([0, ix], [0, iy]); ti.set_data([ix], [iy])
        k = max(int(len(wt) * f / frames), 2)
        wv_v.set_data(wt[:k], Vm * np.sin(wt[:k]))
        wv_i.set_data(wt[:k], Im * np.sin(wt[:k] - phi))
        hv.set_data([a], [vy]); hi.set_data([a], [iy])
        # dotted links from phasor tips to waveform points (figure coordinates)
        for ln, (px, py), (qx, qy), axs in ((lk1, (vx, vy), (a, vy), None), (lk2, (ix, iy), (a, iy), None)):
            p = fig.transFigure.inverted().transform(ax.transData.transform((px, py)))
            q = fig.transFigure.inverted().transform(wv.transData.transform((qx, qy)))
            ln.set_data([p[0], q[0]], [p[1], q[1]])
        return pv, pi_

    render(fig, update, frames, C210 / "phasor.mp4")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "rc"):
        rc_charging()
    if which in ("all", "phasor"):
        phasor()
