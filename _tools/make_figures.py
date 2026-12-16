"""
make_figures.py - regenerate every schematic, course cover and brand asset.

    python _tools/make_figures.py            # run from the project root

Edit a drawing -> run this script -> re-render the site.  Each function below
is one figure; copy one as a starting point for a new schematic.
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from circuits import Schematic  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
C201 = ROOT / "2026-2027/fall/ece201-circuit-analysis"
C210 = ROOT / "2026-2027/fall/mec210-electrical-fundamentals"
C105 = ROOT / "archive/2025-2026/fall/ece105-intro-to-ee"

OHM = r"\mathrm{k\Omega}"


def out(folder, name):
    p = folder / name
    p.parent.mkdir(parents=True, exist_ok=True)
    return p


# ======================================================================
# ECE 201 - Circuit Analysis
# ======================================================================
def nodal():
    s = Schematic(8.4, 3.6)
    top, bot = 2.9, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$12\,\mathrm{V}$", plus="q")
    s.resistor((0.9, top), (3.0, top), rf"$R_1=1\,{OHM}$")
    s.resistor((3.0, top), (3.0, bot), rf"$R_2=2\,{OHM}$", side="right", off=0.2)
    s.resistor((3.0, top), (5.4, top), rf"$R_3=2\,{OHM}$")
    s.resistor((5.4, top), (5.4, bot), rf"$R_4=1\,{OHM}$", side="right", off=0.2)
    s.wire((5.4, top), (7.2, top))
    s.isource((7.2, bot), (7.2, top), r"$2\,\mathrm{mA}$", side="right")
    s.wire((0.9, bot), (7.2, bot))
    for x in (3.0, 5.4):
        s.dot(x, top)
        s.dot(x, bot)
    s.text(3.0, top + 0.42, "$V_A$")
    s.text(5.4, top + 0.42, "$V_B$")
    s.ground(3.0, bot)
    s.save(out(C201 / "tutorials/figures", "nodal-circuit.svg"))


def rc_charging():
    s = Schematic(6.6, 3.4)
    top, bot = 2.7, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$V_s=5\,\mathrm{V}$", plus="q")
    s.switch((0.9, top), (2.5, top), "$t=0$")
    s.resistor((2.5, top), (4.5, top), rf"$R=10\,{OHM}$")
    s.wire((4.5, top), (5.5, top))
    s.capacitor((5.5, top), (5.5, bot), r"$C=100\,\mathrm{nF}$", side="right")
    s.wire((0.9, bot), (5.5, bot))
    s.dot(3.2, bot)
    s.ground(3.2, bot)
    s.arrow((4.65, top + 0.3), (5.3, top + 0.3))
    s.text(4.98, top + 0.55, "$i(t)$")
    s.text(5.18, top - 0.38, "+")
    s.text(5.18, bot + 0.38, "\u2212")
    s.text(4.85, 1.8, "$v_C$")
    s.save(out(C201 / "tutorials/figures", "rc-charging.svg"))


def thevenin():
    s = Schematic(6.4, 3.4)
    top, bot = 2.7, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$12\,\mathrm{V}$", plus="q")
    s.resistor((0.9, top), (2.9, top), rf"$R_1=4\,{OHM}$")
    s.resistor((2.9, top), (2.9, bot), rf"$R_2=6\,{OHM}$", side="right", off=0.2)
    s.wire((2.9, top), (4.8, top))
    s.wire((0.9, bot), (4.8, bot))
    s.dot(2.9, top)
    s.dot(2.9, bot)
    s.terminal(4.8, top)
    s.terminal(4.8, bot)
    s.text(5.05, top, "a", ha="left")
    s.text(5.05, bot, "b", ha="left")
    s.text(4.8, 1.8, r"$R_L$ goes here", ha="left", size=11)
    s.arrow((4.55, 1.55), (4.55, 1.05), head=10)
    s.arrow((4.55, 1.9), (4.55, 2.4), head=10)
    s.save(out(C201 / "assignments/figures", "thevenin.svg"))


def mesh():
    s = Schematic(7.6, 3.6)
    top, bot, xl, xm, xr = 2.9, 0.9, 0.9, 3.4, 6.2
    s.vsource((xl, bot), (xl, top), r"$V_1=9\,\mathrm{V}$", plus="q")
    s.resistor((xl, top), (xm, top), rf"$R_1=1\,{OHM}$")
    s.resistor((xm, top), (xm, bot), rf"$R_3$" + "\n" + rf"$2\,{OHM}$", side="right", off=0.2)
    s.resistor((xm, top), (xr, top), rf"$R_2=3\,{OHM}$")
    s.vsource((xr, bot), (xr, top), r"$V_2=4\,\mathrm{V}$", side="right", plus="q")
    s.wire((xl, bot), (xr, bot))
    s.dot(xm, top)
    s.dot(xm, bot)
    s.loop_arrow(((xl + xm) / 2, 1.9), 0.42, "$I_1$")
    s.loop_arrow(((xm + xr) / 2 + 0.15, 1.9), 0.42, "$I_2$")
    s.save(out(C201 / "assignments/figures", "mesh.svg"))


def rl_circuit():
    s = Schematic(6.6, 3.4)
    top, bot = 2.7, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$24\,\mathrm{V}$", plus="q")
    s.switch((0.9, top), (2.5, top), "$t=0$")
    s.resistor((2.5, top), (4.5, top), r"$R=80\,\Omega$")
    s.wire((4.5, top), (5.5, top))
    s.inductor((5.5, top), (5.5, bot), r"$L=40\,\mathrm{mH}$", side="right", off=0.4)
    s.wire((0.9, bot), (5.5, bot))
    s.arrow((4.65, top + 0.3), (5.3, top + 0.3))
    s.text(4.98, top + 0.55, "$i(t)$")
    s.save(out(C201 / "assignments/figures", "rl-circuit.svg"))


# ======================================================================
# MEC 210 - Electrical Fundamentals (Mechanical Engineering)
# ======================================================================
def series_rlc():
    s = Schematic(7.4, 3.5)
    top, bot = 2.8, 0.9
    s.vsource((0.9, bot), (0.9, top), "$230\\,\\mathrm{V}_{rms}$\n$50\\,\\mathrm{Hz}$", ac=True)
    s.resistor((0.9, top), (2.7, top), r"$R=40\,\Omega$")
    s.inductor((2.7, top), (4.5, top), r"$L=100\,\mathrm{mH}$", off=0.24)
    s.wire((4.5, top), (5.6, top))
    s.capacitor((5.6, top), (5.6, bot), r"$C=200\,\mu\mathrm{F}$", side="right")
    s.wire((0.9, bot), (5.6, bot))
    s.arrow((4.7, top + 0.3), (5.4, top + 0.3))
    s.text(5.05, top + 0.55, r"$\mathbf{I}$")
    s.save(out(C210 / "tutorials/figures", "series-rlc.svg"))


def pf_correction():
    s = Schematic(7.6, 3.5)
    top, bot = 2.8, 0.9
    s.vsource((0.9, bot), (0.9, top), "$230\\,\\mathrm{V}_{rms}$\n$50\\,\\mathrm{Hz}$", ac=True)
    s.wire((0.9, top), (5.9, top))
    s.wire((0.9, bot), (5.9, bot))
    s.capacitor((3.4, top), (3.4, bot), "$C=\\,?$", side="right")
    s.dot(3.4, top)
    s.dot(3.4, bot)
    s.wire((5.9, top), (5.9, 2.4))
    s.wire((5.9, 1.4), (5.9, bot))
    s.box((5.9, 1.9), 2.0, 1.0, "Motor load\n$5\\,\\mathrm{kW}$, pf $0.8$ lag")
    s.save(out(C210 / "assignments/figures", "pf-correction.svg"))


# ======================================================================
# ECE 105 - Intro to EE (archive example)
# ======================================================================
def divider(loaded=False):
    s = Schematic(7.2, 3.5)
    top, bot = 2.8, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$V_{in}=9\,\mathrm{V}$", plus="q")
    s.resistor((0.9, top), (3.0, top), rf"$R_1=2.2\,{OHM}$")
    s.resistor((3.0, top), (3.0, bot), rf"$R_2=4.7\,{OHM}$", side="right", off=0.2)
    s.wire((3.0, top), (5.0, top))
    s.wire((0.9, bot), (5.0, bot))
    s.dot(3.0, top)
    s.dot(3.0, bot)
    s.ground(0.9, bot)
    if loaded:
        s.resistor((5.0, top), (5.0, bot), rf"$R_L=10\,{OHM}$", side="right", off=0.2)
        s.dot(5.0, top)
        s.dot(5.0, bot)
        s.text(4.0, top + 0.3, "$V_{out}$")
    else:
        s.terminal(5.0, top)
        s.terminal(5.0, bot)
        s.text(5.3, 1.85, "$V_{out}$", ha="left")
        s.text(4.75, top - 0.3, "+")
        s.text(4.75, bot + 0.3, "\u2212")
    s.save(out(C105 / "tutorials/figures", "voltage-divider-loaded.svg" if loaded else "voltage-divider.svg"))


def resistor_network():
    s = Schematic(7.0, 3.5)
    top, bot = 2.8, 0.9
    s.vsource((0.9, bot), (0.9, top), r"$12\,\mathrm{V}$", plus="q")
    s.resistor((0.9, top), (2.7, top), rf"$R_1=1\,{OHM}$")
    s.wire((2.7, top), (4.9, top))
    s.resistor((3.4, top), (3.4, bot), rf"$R_2=3\,{OHM}$", side="left", off=0.2)
    s.resistor((4.9, top), (4.9, bot), rf"$R_3=6\,{OHM}$", side="right", off=0.2)
    s.resistor((3.4, bot), (0.9, bot), rf"$R_4=1\,{OHM}$", side="below", off=0.2)
    s.wire((3.4, bot), (4.9, bot))
    for p in ((3.4, top), (3.4, bot), (0.9, bot)):
        s.dot(*p)
    s.ground(0.9, bot)
    s.save(out(C105 / "assignments/figures", "resistor-network.svg"))


# ======================================================================
# Course covers (640x360 SVG, graticule + a characteristic trace)
# ======================================================================
def cover(folder, code, kind):
    W, H = 640, 360
    grid = "".join(f'<path d="M{x} 0V{H}" />' for x in range(236, W + 1, 40)) + \
           "".join(f'<path d="M196 {y}H{W}" />' for y in range(40, H + 1, 40))
    xs = range(236, 593, 4)
    if kind == "rc":
        pts = [(x, 252 - 126 * (1 - math.exp(-(x - 236) / 110))) for x in xs]
        extra = '<path d="M236 104H592" stroke="#101D2A" stroke-width="1" stroke-dasharray="7 7" opacity=".55"/>'
    elif kind == "sine":
        pts = [(x, 186 - 64 * math.sin((x - 236) / 356 * 4 * math.pi)) for x in xs]
        extra = '<path d="M236 104H592" stroke="#101D2A" stroke-width="1" stroke-dasharray="7 7" opacity=".55"/>'
    else:
        pts = []
        for x in xs:
            ph = ((x - 236) / 56) % 2
            pts.append((x, 160 if ph < 1 else 214))
        extra = ""
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{code} course packet cover">
<rect width="{W}" height="{H}" fill="#EAF1F7"/>
<g stroke="#C5D4E1" stroke-width="1" fill="none">{grid}</g>
<rect width="196" height="{H}" fill="#9EC9E4"/>
<rect x="12" y="12" width="172" height="336" fill="none" stroke="#0E1E2B" stroke-opacity=".38"/>
<text x="98" y="206" fill="#0E1E2B" font-family="Arial, Helvetica, sans-serif" font-size="28" font-weight="700" letter-spacing="2" text-anchor="middle" transform="rotate(-90 98 206)">COURSE PACKET</text>
{extra}
<path d="{d}" fill="none" stroke="#17556E" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<path d="M236 78H592" stroke="#101D2A" stroke-width="1"/>
<text x="236" y="62" fill="#101D2A" font-family="Arial, Helvetica, sans-serif" font-size="13" font-weight="700" letter-spacing="1.8">{code}</text>
<text x="236" y="298" fill="#566B7C" font-family="monospace" font-size="11" letter-spacing="1">TUTORIALS · ASSIGNMENTS · COURSE NOTES</text>
<rect x="560" y="304" width="32" height="32" fill="#1D5578"/>
</svg>'''
    (folder / "cover.svg").write_text(svg, encoding="utf-8")

# ======================================================================
# Brand assets
# ======================================================================
def brand():
    a = ROOT / "assets"
    a.mkdir(exist_ok=True)

    def graticule(W, H, step):
        return "".join(f'<path d="M{x} 0V{H}"/>' for x in range(0, W + 1, step)) + \
               "".join(f'<path d="M0 {y}H{W}"/>' for y in range(0, H + 1, step))

    # --- hero: RC step response on an oscilloscope graticule
    W, H = 1600, 640
    pts = [(x, 470 - 300 * (1 - math.exp(-(x - 140) / 260))) for x in range(140, 1561, 8)]
    d = "M" + " L".join(f"{x} {y:.1f}" for x, y in pts)
    tau_x = 140 + 260
    tau_y = 470 - 300 * (1 - math.exp(-1))
    hero = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<defs><filter id="glow" x="-5%" y="-20%" width="110%" height="140%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#0c1626" stop-opacity=".92"/><stop offset=".62" stop-color="#0c1626" stop-opacity=".35"/><stop offset="1" stop-color="#0c1626" stop-opacity="0"/></linearGradient></defs>
<rect width="{W}" height="{H}" fill="#0c1626"/>
<g stroke="#1b2f4d" stroke-width="1.2" fill="none">{graticule(W, H, 80)}</g>
<path d="M0 {H/2}H{W}M{W/2} 0V{H}" stroke="#2a4468" stroke-width="1.6"/>
<path d="M140 170H{W}" stroke="#fbbf24" stroke-width="2" stroke-dasharray="10 9" opacity=".75"/>
<path d="M{tau_x} {tau_y:.1f}V470M140 {tau_y:.1f}H{tau_x}" stroke="#7aa7ff" stroke-width="1.6" stroke-dasharray="4 7" opacity=".8"/>
<path d="{d}" fill="none" stroke="#5eead4" stroke-width="5" stroke-linejoin="round" filter="url(#glow)"/>
<circle cx="{tau_x}" cy="{tau_y:.1f}" r="9" fill="#fbbf24"/>
<g font-family="ui-monospace, Menlo, Consolas, monospace" fill="#8fb0e0" font-size="26">
<text x="{tau_x+16}" y="{tau_y+44:.1f}">t = τ, 63.2 %</text>
<text x="{W-560}" y="150" fill="#fbbf24">V_s</text>
<text x="{W-560}" y="{H-40}" fill="#8fb0e0" opacity=".9">v(t) = V_s (1 − e^(−t/τ))</text>
</g>
<rect width="{W}" height="{H}" fill="url(#fade)"/>
</svg>'''
    (a / "hero-trace.svg").write_text(hero, encoding="utf-8")

    # --- slim banner used behind every page title
    W, H = 1600, 240
    pts = [(x, 120 - 55 * math.sin(x / 1600 * 6 * math.pi)) for x in range(0, W + 1, 8)]
    d = "M" + " L".join(f"{x} {y:.1f}" for x, y in pts)
    banner = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">
<rect width="{W}" height="{H}" fill="#0c1626"/>
<g stroke="#1b2f4d" stroke-width="1.2" fill="none">{graticule(W, H, 60)}</g>
<path d="{d}" fill="none" stroke="#5eead4" stroke-width="3" opacity=".35"/>
</svg>'''
    (a / "banner.svg").write_text(banner, encoding="utf-8")

    # --- logo / favicon: a packet cover with a signal monogram
    logo = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" fill="#9EC9E4"/>
<path d="M15 19 L23 47 L32 29 L41 47 L49 19" fill="none" stroke="#0E1E2B" stroke-width="5" stroke-linecap="square" stroke-linejoin="miter"/>
<rect x="50" y="9" width="5" height="13" fill="#1D5578"/>
</svg>'''
    (a / "logo.svg").write_text(logo, encoding="utf-8")
    (a / "favicon.svg").write_text(logo, encoding="utf-8")

    # --- profile placeholder (replace with your own photo)
    prof = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#17305a"/><stop offset="1" stop-color="#0c1626"/></linearGradient></defs>
<rect width="400" height="400" fill="url(#g)"/>
<circle cx="200" cy="158" r="64" fill="#5eead4" opacity=".9"/>
<path d="M64 400c0-92 62-150 136-150s136 58 136 150z" fill="#5eead4" opacity=".9"/>
</svg>'''
    (a / "profile.svg").write_text(prof, encoding="utf-8")


if __name__ == "__main__":
    # Make one cover:  python _tools/make_figures.py cover "ECE 305" sine path/to/course-folder
    #                  (kinds: rc | sine | square)
    if len(sys.argv) == 5 and sys.argv[1] == "cover":
        cover(Path(sys.argv[4]), sys.argv[2], sys.argv[3])
        print("cover written")
        sys.exit(0)
    for fn in (nodal, rc_charging, thevenin, mesh, rl_circuit, series_rlc, pf_correction,
               resistor_network, brand):
        fn()
    divider(False)
    divider(True)
    cover(C201, "ECE 201", "rc")
    cover(C210, "MEC 210", "sine")
    cover(C105, "ECE 105", "square")
    (ROOT / "_templates/course").mkdir(parents=True, exist_ok=True)
    cover(ROOT / "_templates/course", "COURSE", "rc")
    print("figures written")
