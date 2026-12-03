"""
circuits.py - a tiny, dependency-light schematic helper (matplotlib only).

Every schematic in the portal is drawn with this module and exported as SVG,
so the figures are crisp, small, and editable (open them in Inkscape if you
prefer to tweak by hand).  Coordinates are in inches; (0, 0) is bottom-left.

    s = Schematic(6, 3)
    s.vsource((0.8, 0.8), (0.8, 2.6), "$12\\,\\mathrm{V}$", plus="q")
    s.resistor((0.8, 2.6), (3.0, 2.6), "$R_1$")
    s.save("figures/example.svg")

Two-terminal parts take two points p -> q (they must share x or y).  Labels
are placed on the `side` ("above" | "below" | "left" | "right") of the part.
"""
import math

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc, Circle, Rectangle

INK = "#16233a"
plt.rcParams.update({
    "svg.fonttype": "path",         # text becomes outlines: renders the same everywhere
    "svg.hashsalt": "ta-portal",    # reproducible output (clean git diffs)
    "mathtext.fontset": "stix",
    "font.family": "STIXGeneral",
})


class Schematic:
    def __init__(self, width, height, lw=1.8, fontsize=13):
        self.lw, self.fs = lw, fontsize
        self.fig = plt.figure(figsize=(width, height))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, width)
        self.ax.set_ylim(0, height)
        self.ax.set_aspect("equal")
        self.ax.axis("off")

    # ---------------------------------------------------------------- basics
    def _line(self, pts, **kw):
        xs, ys = zip(*pts)
        self.ax.plot(xs, ys, color=kw.pop("color", INK), lw=kw.pop("lw", self.lw),
                     solid_capstyle="round", solid_joinstyle="round",
                     zorder=kw.pop("zorder", 3), **kw)

    def wire(self, *pts):
        self._line(pts)

    def dot(self, x, y, r=0.055):
        self.ax.add_patch(Circle((x, y), r, color=INK, zorder=5))

    def terminal(self, x, y, r=0.06):
        self.ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=self.lw, zorder=5))

    def text(self, x, y, s, ha="center", va="center", size=None, color=INK, **kw):
        self.ax.text(x, y, s, ha=ha, va=va, fontsize=size or self.fs, color=color, zorder=6, **kw)

    def ground(self, x, y):
        """Ground symbol hanging below point (x, y)."""
        self._line([(x, y), (x, y - 0.14)])
        for i, w in enumerate((0.3, 0.19, 0.08)):
            self._line([(x - w, y - 0.14 - 0.08 * i), (x + w, y - 0.14 - 0.08 * i)])

    def arrow(self, p, q, color=INK, lw=None, head=13):
        self.ax.annotate("", xy=q, xytext=p, zorder=6, arrowprops=dict(
            arrowstyle="-|>", color=color, lw=lw or self.lw * 0.8,
            mutation_scale=head, shrinkA=0, shrinkB=0))

    def loop_arrow(self, c, r, label, clockwise=True):
        """Mesh-current arrow: an almost-complete circle with a head."""
        self.ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=40, theta2=320, color=INK, lw=self.lw * 0.8, zorder=4))
        pt = lambda a: (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))
        self.arrow(pt(54), pt(40), head=12) if clockwise else self.arrow(pt(306), pt(320), head=12)
        self.text(c[0], c[1], label)

    def box(self, c, w, h, label=None, fc="#eef2fa"):
        self.ax.add_patch(Rectangle((c[0] - w / 2, c[1] - h / 2), w, h, fc=fc, ec=INK, lw=self.lw, zorder=4))
        if label:
            self.text(c[0], c[1], label)

    # --------------------------------------------------- two-terminal helpers
    @staticmethod
    def _frame(p, q):
        (x1, y1), (x2, y2) = p, q
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -uy, ux
        return (lambda s, t=0.0: (cx + s * ux + t * nx, cy + s * uy + t * ny)), (cx, cy)

    def _label(self, c, label, side, off):
        if not label:
            return
        dx, dy = {"above": (0, off), "below": (0, -off), "left": (-off, 0), "right": (off, 0)}[side]
        ha = {"left": "right", "right": "left"}.get(side, "center")
        va = {"above": "bottom", "below": "top"}.get(side, "center")
        self.text(c[0] + dx, c[1] + dy, label, ha=ha, va=va)

    # ------------------------------------------------------------- the parts
    def resistor(self, p, q, label=None, side="above", off=0.22, half=0.55, amp=0.13, peaks=7):
        T, c = self._frame(p, q)
        pts = [p, T(-half)]
        step = 2 * half / peaks
        for i in range(peaks):
            pts.append(T(-half + (i + 0.5) * step, amp if i % 2 == 0 else -amp))
        pts += [T(half), q]
        self._line(pts)
        self._label(c, label, side, off)

    def capacitor(self, p, q, label=None, side="above", off=0.34, gap=0.1, plate=0.3):
        T, c = self._frame(p, q)
        self._line([p, T(-gap)])
        self._line([T(gap), q])
        self._line([T(-gap, -plate), T(-gap, plate)])
        self._line([T(gap, -plate), T(gap, plate)])
        self._label(c, label, side, off)

    def inductor(self, p, q, label=None, side="above", off=0.2, loops=4, r=0.13):
        T, c = self._frame(p, q)
        half = loops * r
        pts = [p, T(-half)]
        for k in range(loops):
            cs = -half + r + 2 * r * k
            pts += [T(cs + r * math.cos(a), r * math.sin(a)) for a in np.linspace(math.pi, 0, 18)]
        pts += [T(half), q]
        self._line(pts)
        self._label(c, label, side, off)

    def vsource(self, p, q, label=None, side="left", plus="q", off=0.42, r=0.32, ac=False):
        T, c = self._frame(p, q)
        self._line([p, T(-r)])
        self._line([T(r), q])
        self.ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=self.lw, zorder=4))
        if ac:
            xs = np.linspace(-0.19, 0.19, 40)
            self._line([T(s, 0.1 * math.sin(math.pi * s / 0.19)) for s in xs], zorder=5)
        else:
            sgn = 1 if plus == "q" else -1
            for s, ch in ((0.15 * sgn, "+"), (-0.15 * sgn, "\u2212")):
                x, y = T(s)
                self.text(x, y, ch, size=self.fs + 1)
        self._label(c, label, side, off)

    def isource(self, p, q, label=None, side="left", direction="q", off=0.42, r=0.32):
        T, c = self._frame(p, q)
        self._line([p, T(-r)])
        self._line([T(r), q])
        self.ax.add_patch(Circle(c, r, fc="white", ec=INK, lw=self.lw, zorder=4))
        a, b = (T(-0.17), T(0.17)) if direction == "q" else (T(0.17), T(-0.17))
        self.arrow(a, b, head=14)
        self._label(c, label, side, off)

    def switch(self, p, q, label=None, side="above", off=0.3, closed=False):
        T, c = self._frame(p, q)
        a, b = T(-0.35), T(0.35)
        self._line([p, a])
        self._line([b, q])
        self.terminal(*a)
        self.terminal(*b)
        self._line([a, b if closed else T(0.3, 0.3)])
        self._label(c, label, side, off)

    # ----------------------------------------------------------------- save
    def save(self, path, pad=0.12):
        self.fig.savefig(path, bbox_inches="tight", pad_inches=pad, facecolor="white",
                         metadata={"Date": None} if str(path).endswith(".svg") else None)
        plt.close(self.fig)
