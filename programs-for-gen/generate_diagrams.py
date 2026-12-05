import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mpl")

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Wedge, Rectangle, Polygon

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "images"))
os.makedirs(OUT_DIR, exist_ok=True)

# Dual-mode palette (crisp on both #ffffff Light and #121212 Dark backgrounds)
SLATE = "#5f748d"
GRID_SLATE = "#788a9f"
BLUE = "#2563eb"
TEAL = "#0d9488"
GREEN = "#16a34a"
AMBER = "#d97706"
ORANGE = "#ea580c"
RED = "#dc2626"
PURPLE = "#9333ea"
DARK_TEXT = "#1e293b"
MUTED_DARK = "#475569"

CARD_BG = {
    "slate": "#f8fafc",
    "blue": "#eff6ff",
    "blue_strong": "#dbeafe",
    "teal": "#ccfbf1",
    "green": "#dcfce7",
    "amber": "#fef9c3",
    "red": "#fee2e2",
    "purple": "#f3e8ff",
}


def save_fig(fig, name):
    fig.patch.set_alpha(0.0)
    for a in fig.axes:
        a.patch.set_alpha(0.0)
    path = os.path.join(OUT_DIR, name)
    fig.savefig(path, dpi=220, transparent=True, bbox_inches="tight", pad_inches=0.14)
    plt.close(fig)


def draw_card(ax, x, y, w, h, fc=CARD_BG["slate"], ec=SLATE, pad=0.06, lw=1.9, radius=0.12, ls="-", zorder=3):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad={pad},rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder,
    )
    ax.add_patch(patch)
    return (x - pad, y - pad, x + w + pad, y + h + pad)


def draw_arrow(ax, start, end, color=SLATE, lw=2.2, rad=0.0, ls="-", zorder=6, head_w=0.28, head_l=0.40):
    kw = dict(
        arrowstyle=f"-|>,head_width={head_w},head_length={head_l}",
        color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0,
    )
    if abs(rad) > 1e-6:
        kw["connectionstyle"] = f"arc3,rad={rad}"
    ax.annotate("", xy=end, xytext=start, arrowprops=kw, zorder=zorder)


def style_ax(ax, title="", xlabel="", ylabel=""):
    ax.patch.set_alpha(0.0)
    ax.grid(True, color=GRID_SLATE, alpha=0.25, linestyle="--", linewidth=0.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color(SLATE)
        ax.spines[sp].set_linewidth(1.4)
    ax.tick_params(colors=SLATE, labelsize=9)
    if title:
        ax.set_title(title, color=SLATE, fontsize=11, fontweight="bold", pad=10)
    if xlabel:
        ax.set_xlabel(xlabel, color=SLATE, fontsize=9.5, fontweight="bold")
    if ylabel:
        ax.set_ylabel(ylabel, color=SLATE, fontsize=9.5, fontweight="bold")


def badge(ax, x, y, text, fc, ec, text_color=DARK_TEXT, fontsize=8.8, ha="center", va="center", zorder=8):
    ax.text(
        x, y, text, color=text_color, fontsize=fontsize, fontweight="bold",
        ha=ha, va=va, zorder=zorder,
        bbox=dict(boxstyle="round,pad=0.32", facecolor=fc, edgecolor=ec, lw=1.6),
    )


# -----------------------------------------------------------------------------
# 1. unit1_motion_graphs.png (Topic 1.3: x(t), v(t), a(t) slopes & areas)
# -----------------------------------------------------------------------------
def gen_unit1_motion_graphs():
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.3), dpi=220)
    fig.patch.set_alpha(0.0)
    t = np.linspace(0, 4.0, 300)
    a0 = 2.0
    v0 = 1.0
    x = v0 * t + 0.5 * a0 * t ** 2
    v = v0 + a0 * t
    a = np.full_like(t, a0)

    # Panel 1: x(t)
    ax = axes[0]
    style_ax(ax, "Position vs. Time: x(t)", "Time t (s)", "Position x (m)")
    ax.plot(t, x, color=BLUE, lw=2.8, zorder=4)
    # Tangent line at t = 2.5 s -> x = 8.75, slope v = 6 m/s
    t_tan = np.linspace(1.6, 3.4, 50)
    x_tan = 8.75 + 6.0 * (t_tan - 2.5)
    ax.plot(t_tan, x_tan, color=ORANGE, lw=2.0, ls="--", zorder=5)
    ax.scatter([2.5], [8.75], color=ORANGE, s=46, zorder=6)
    ax.annotate(
        "Tangent slope\n= v(t) = 6 m/s",
        xy=(2.5, 8.75), xytext=(0.45, 16.5),
        color=DARK_TEXT, fontsize=8.5, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.35", fc=CARD_BG["amber"], ec=AMBER, lw=1.5),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.8, shrinkA=0, shrinkB=4),
        zorder=8,
    )
    ax.set_xlim(0, 4.2)
    ax.set_ylim(0, 24)

    # Panel 2: v(t)
    ax = axes[1]
    style_ax(ax, "Velocity vs. Time: v(t)", "Time t (s)", "Velocity v (m/s)")
    ax.plot(t, v, color=TEAL, lw=2.8, zorder=4)
    ax.fill_between(t, 0, v, color=TEAL, alpha=0.22, zorder=2)
    ax.plot([1.0, 3.0, 3.0], [3.0, 3.0, 7.0], color=PURPLE, lw=1.8, ls=":", zorder=5)
    badge(ax, 1.45, 8.8, "Slope = a = +2 m/s²", CARD_BG["purple"], PURPLE, fontsize=8.5)
    draw_arrow(ax, (2.25, 8.0), (2.75, 6.7), color=PURPLE, lw=1.7)
    badge(ax, 2.55, 2.1, "Shaded Area\n= Δx = 20 m", CARD_BG["teal"], TEAL, fontsize=8.5)
    ax.set_xlim(0, 4.2)
    ax.set_ylim(0, 11.0)

    # Panel 3: a(t)
    ax = axes[2]
    style_ax(ax, "Acceleration vs. Time: a(t)", "Time t (s)", "Acceleration a (m/s²)")
    ax.plot(t, a, color=RED, lw=2.8, zorder=4)
    ax.fill_between(t, 0, a, color=RED, alpha=0.20, zorder=2)
    badge(ax, 2.0, 1.0, "Shaded Area\n= Δv = (2)(4) = +8 m/s", CARD_BG["red"], RED, fontsize=8.5)
    badge(ax, 2.0, 3.25, "Constant Acceleration\na = +2.0 m/s²", CARD_BG["slate"], SLATE, fontsize=8.4)
    ax.set_xlim(0, 4.2)
    ax.set_ylim(0, 4.2)

    fig.suptitle(
        "Constant Acceleration Kinematics: Connecting x(t), v(t), and a(t) via Slopes & Areas",
        color=SLATE, fontsize=12, fontweight="bold", y=1.02,
    )
    fig.tight_layout()
    save_fig(fig, "unit1_motion_graphs.png")


# -----------------------------------------------------------------------------
# 2. unit2_gravity_inverse_square.png (Topic 2.6: g(r) = GM / r^2)
# -----------------------------------------------------------------------------
def gen_unit2_gravity_inverse_square():
    fig, ax = plt.subplots(figsize=(10.2, 4.8), dpi=220)
    style_ax(
        ax,
        "Inverse-Square Law of Universal Gravitation: g(r) = GM / r²",
        "Distance from Planet Center (r / R_E)",
        "Gravitational Field Strength g (N/kg)",
    )
    r = np.linspace(1.0, 4.5, 400)
    g = 9.8 / (r ** 2)
    ax.plot(r, g, color=BLUE, lw=3.0, zorder=4, label="g(r) = g_0 · (R_E / r)²")
    ax.fill_between(r, 0, g, color=BLUE, alpha=0.14, zorder=2)

    pts = [
        (1.0, 9.8, "Surface (1 R_E)\ng = 9.8 N/kg", (1.68, 9.5), CARD_BG["blue_strong"], BLUE),
        (2.0, 9.8 / 4, "2 R_E → 1/4 g\n(2.45 N/kg)", (2.45, 5.4), CARD_BG["teal"], TEAL),
        (3.0, 9.8 / 9, "3 R_E → 1/9 g\n(1.09 N/kg)", (3.35, 3.1), CARD_BG["amber"], AMBER),
        (4.0, 9.8 / 16, "4 R_E → 1/16 g\n(0.61 N/kg)", (3.95, 1.65), CARD_BG["purple"], PURPLE),
    ]
    for rx, gy, txt, xytext, fc, ec in pts:
        ax.scatter([rx], [gy], color=ec, s=65, zorder=6)
        ax.plot([rx, rx], [0, gy], color=ec, ls=":", lw=1.3, alpha=0.75)
        ax.annotate(
            txt, xy=(rx, gy), xytext=xytext,
            color=DARK_TEXT, fontsize=8.6, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.32", fc=fc, ec=ec, lw=1.6),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.8, shrinkA=0, shrinkB=5),
            zorder=8,
        )

    ax.set_xlim(0.85, 4.55)
    ax.set_ylim(0, 11.4)
    ax.set_xticks([1, 2, 3, 4])
    ax.set_xticklabels(["1 R_E", "2 R_E", "3 R_E", "4 R_E"])
    ax.legend(loc="upper right", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=9)
    save_fig(fig, "unit2_gravity_inverse_square.png")


# -----------------------------------------------------------------------------
# 3. unit2_friction_graph.png (Topic 2.7: Static vs. Kinetic Friction)
# -----------------------------------------------------------------------------
def gen_unit2_friction_graph():
    fig, ax = plt.subplots(figsize=(10.2, 4.8), dpi=220)
    style_ax(
        ax,
        "Friction Force vs. Applied Force: Static Ramp & Kinetic Plateau",
        "Applied Horizontal Force F_app (N)",
        "Friction Force Magnitude f (N)",
    )
    f_s_max = 30.0
    f_k = 21.0

    # Static region (0 -> 30)
    ax.plot([0, f_s_max], [0, f_s_max], color=BLUE, lw=3.2, zorder=5, label="Static: f_s = F_app (matches pull)")
    ax.fill_between([0, f_s_max], [0, 0], [0, f_s_max], color=BLUE, alpha=0.14, zorder=2)

    # Drop at breakaway
    ax.plot([f_s_max, f_s_max], [f_s_max, f_k], color=RED, lw=2.2, ls="--", zorder=5)
    ax.scatter([f_s_max], [f_s_max], color=RED, s=70, zorder=7)
    ax.scatter([f_s_max], [f_k], facecolor="none", edgecolor=TEAL, s=70, lw=2.2, zorder=7)

    # Kinetic region (30 -> 58)
    ax.plot([f_s_max, 58], [f_k, f_k], color=TEAL, lw=3.2, zorder=5, label="Kinetic: f_k = μ_k F_N (constant)")
    ax.fill_between([f_s_max, 58], [0, 0], [f_k, f_k], color=TEAL, alpha=0.14, zorder=2)

    # Region divider & annotations
    ax.axvline(f_s_max, color=GRID_SLATE, ls=":", lw=1.4, zorder=1)
    badge(ax, 14.5, 29.0, "STATIC REGION (At Rest)\nNo sliding: f_s adjusts to match F_app", CARD_BG["blue"], BLUE, fontsize=8.8)
    badge(ax, 44.5, 29.0, "KINETIC REGION (Sliding)\nf_k = μ_k F_N stays constant (μ_k < μ_s)", CARD_BG["teal"], TEAL, fontsize=8.8)

    ax.annotate(
        "Max Static Friction\nf_s,max = μ_s F_N\n(object breaks free)",
        xy=(f_s_max, f_s_max), xytext=(39.5, 38.5),
        color=DARK_TEXT, fontsize=8.6, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.35", fc=CARD_BG["red"], ec=RED, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    badge(ax, 18.0, 10.5, "Slope = 1\n(f_s = F_app)", CARD_BG["slate"], SLATE, fontsize=8.4)

    ax.set_xlim(0, 60)
    ax.set_ylim(0, 46)
    ax.legend(loc="lower right", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.8)
    save_fig(fig, "unit2_friction_graph.png")


# -----------------------------------------------------------------------------
# 4. unit2_hookes_law_graph.png (Topic 2.8: |Fs| vs |Δx| slope = k, area = Us)
# -----------------------------------------------------------------------------
def gen_unit2_hookes_law_graph():
    fig, ax = plt.subplots(figsize=(10.0, 4.7), dpi=220)
    style_ax(
        ax,
        "Hooke's Law Graph: Slope = Spring Constant k, Area = Elastic PE",
        "Spring Stretch |Δx| (m)",
        "Spring Force Magnitude |F_s| (N)",
    )
    k = 49.0  # Matches worked example: 0.50 kg * 9.8 / 0.10 m = 49 N/m
    dx = np.linspace(0, 0.20, 200)
    fs = k * dx

    ax.plot(dx, fs, color=BLUE, lw=3.0, zorder=5, label="|F_s| = k |Δx|  (k = 49 N/m)")
    dx_ex = np.linspace(0, 0.10, 100)
    ax.fill_between(dx_ex, 0, k * dx_ex, color=GREEN, alpha=0.22, zorder=2)
    ax.scatter([0.10], [4.9], color=AMBER, s=75, zorder=7)
    ax.plot([0.10, 0.10], [0, 4.9], color=AMBER, ls="--", lw=1.6)
    ax.plot([0, 0.10], [4.9, 4.9], color=AMBER, ls="--", lw=1.6)

    # Rise/Run triangle between 0.10 and 0.18
    ax.plot([0.10, 0.18, 0.18], [4.9, 4.9, 8.82], color=PURPLE, lw=1.8, ls=":", zorder=5)
    badge(ax, 0.145, 3.6, "Δx = 0.08 m", CARD_BG["purple"], PURPLE, fontsize=8.2)
    badge(ax, 0.182, 6.85, "ΔF = 3.92 N", CARD_BG["purple"], PURPLE, fontsize=8.2, ha="left")
    badge(ax, 0.135, 9.7, "Slope = ΔF / Δx = k = 49 N/m", CARD_BG["blue_strong"], BLUE, fontsize=9.0)

    ax.annotate(
        "Worked Example Equilibrium\nΔx = 0.10 m, F_s = mg = 4.9 N",
        xy=(0.10, 4.9), xytext=(0.045, 7.6),
        color=DARK_TEXT, fontsize=8.4, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.33", fc=CARD_BG["amber"], ec=AMBER, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    badge(ax, 0.068, 1.25, "Area = ½ k(Δx)²\n= U_s = 0.245 J", CARD_BG["green"], GREEN, fontsize=8.5)

    ax.set_xlim(0, 0.225)
    ax.set_ylim(0, 11.4)
    ax.legend(loc="upper left", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.8)
    save_fig(fig, "unit2_hookes_law_graph.png")


# -----------------------------------------------------------------------------
# 5. unit3_kinetic_energy_scaling.png (Topic 3.1: K = 1/2 m v^2 quadratic scaling)
# -----------------------------------------------------------------------------
def gen_unit3_kinetic_energy_scaling():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.5), dpi=220, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_alpha(0.0)

    # Left: K vs v parabola
    style_ax(ax1, "Quadratic Scaling: K = ½ m v²  (m = 2 kg)", "Speed v (m/s)", "Kinetic Energy K (J)")
    v = np.linspace(0, 3.4, 300)
    k = v ** 2  # m = 2 kg -> K = v^2
    ax1.plot(v, k, color=BLUE, lw=3.0, zorder=4)
    ax1.fill_between(v, 0, k, color=BLUE, alpha=0.14, zorder=2)

    pts = [
        (1, 1, "1v → 1K (1 J)", (0.85, 3.2), CARD_BG["slate"], SLATE),
        (2, 4, "2v → 4K (4 J)\nDoubling v quadruples K!", (1.28, 7.2), CARD_BG["amber"], AMBER),
        (3, 9, "3v → 9K (9 J)", (2.25, 10.6), CARD_BG["red"], RED),
    ]
    for vx, kx, lbl, xytext, fc, ec in pts:
        ax1.scatter([vx], [kx], color=ec, s=70, zorder=6)
        ax1.annotate(
            lbl, xy=(vx, kx), xytext=xytext,
            color=DARK_TEXT, fontsize=8.4, fontweight="bold", ha="center",
            bbox=dict(boxstyle="round,pad=0.32", fc=fc, ec=ec, lw=1.5),
            arrowprops=dict(arrowstyle="-|>", color=ec, lw=1.7, shrinkA=0, shrinkB=5),
            zorder=8,
        )
    ax1.set_xlim(0, 3.5)
    ax1.set_ylim(0, 12.2)

    # Right: Stopping distance comparison (d_stop ∝ v^2 for constant braking force)
    style_ax(ax2, "Consequence: Stopping Distance (Constant Brake Force)", "Initial Speed", "Relative Stopping Distance")
    labels = ["v₀", "2 v₀", "3 v₀"]
    vals = [1, 4, 9]
    colors = [TEAL, AMBER, RED]
    bars = ax2.bar(labels, vals, width=0.52, color=colors, edgecolor=DARK_TEXT, linewidth=1.3, alpha=0.88, zorder=4)
    for bar, val in zip(bars, vals):
        ax2.text(
            bar.get_x() + bar.get_width() / 2, val + 0.35, f"{val}× d₀",
            ha="center", va="bottom", color=SLATE, fontsize=10, fontweight="bold",
        )
    ax2.set_ylim(0, 11.2)
    badge(ax2, 0.9, 9.6, "F_brake · d = ΔK = ½mv²\n⇒ d ∝ v²", CARD_BG["blue"], BLUE, fontsize=8.6)

    fig.tight_layout()
    save_fig(fig, "unit3_kinetic_energy_scaling.png")


# -----------------------------------------------------------------------------
# 6. unit3_work_force_position.png (Topic 3.2: Area under F_parallel vs x)
# -----------------------------------------------------------------------------
def gen_unit3_work_force_position():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.4), dpi=220)
    fig.patch.set_alpha(0.0)

    # Left: Worked example — constant force over equal intervals
    style_ax(ax1, "Constant Force: Equal Distances → Equal Work", "Position x (m)", "Parallel Force F_∥ (N)")
    ax1.plot([0, 1.0], [10, 10], color=BLUE, lw=3.0, zorder=5)
    ax1.fill_between([0, 0.5], 0, 10, color=BLUE, alpha=0.22, zorder=2)
    ax1.fill_between([0.5, 1.0], 0, 10, color=TEAL, alpha=0.22, zorder=2)
    ax1.axvline(0.5, color=SLATE, ls="--", lw=1.6, zorder=4)
    badge(ax1, 0.25, 5.0, "W₁ = F₀(0.5)\n= ΔK₁", CARD_BG["blue_strong"], BLUE, fontsize=9.0)
    badge(ax1, 0.75, 5.0, "W₂ = F₀(0.5)\n= ΔK₂", CARD_BG["teal"], TEAL, fontsize=9.0)
    badge(ax1, 0.50, 12.2, "Same F₀ & same Δx ⇒ W₁ = W₂ ⇒ ΔK₁ = ΔK₂", CARD_BG["green"], GREEN, fontsize=8.7)
    ax1.set_xlim(0, 1.08)
    ax1.set_ylim(0, 14.2)

    # Right: Variable force with positive and negative work
    style_ax(ax2, "Variable Force: Signed Area Under F_∥(x)", "Position x (m)", "Parallel Force F_∥ (N)")
    ax2.axhline(0, color=SLATE, lw=1.4, zorder=3)
    xp1 = np.array([0.0, 2.0, 4.0])
    fp1 = np.array([0.0, 8.0, 0.0])
    xp2 = np.array([4.0, 6.0])
    fp2 = np.array([0.0, -4.0])
    ax2.plot([0, 2, 4, 6], [0, 8, 0, -4], color=PURPLE, lw=2.8, zorder=5)
    ax2.fill_between(xp1, 0, fp1, color=GREEN, alpha=0.22, zorder=2)
    ax2.fill_between(xp2, 0, fp2, color=RED, alpha=0.22, zorder=2)
    badge(ax2, 2.0, 3.0, "Positive Work\nW_+ = ½(4)(8) = +16 J\n(energy added)", CARD_BG["green"], GREEN, fontsize=8.3)
    badge(ax2, 5.15, -2.5, "Negative Work\nW_- = -4 J", CARD_BG["red"], RED, fontsize=8.3)
    badge(ax2, 4.45, 7.6, "Net Work = +16 - 4 = +12 J = ΔK", CARD_BG["purple"], PURPLE, fontsize=8.6)
    ax2.set_xlim(0, 6.4)
    ax2.set_ylim(-5.5, 10.2)

    fig.tight_layout()
    save_fig(fig, "unit3_work_force_position.png")


# -----------------------------------------------------------------------------
# 7. unit3_universal_potential_energy.png (Topic 3.3: Universal Ug vs Elastic Us)
# -----------------------------------------------------------------------------
def gen_unit3_universal_potential_energy():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=220)
    fig.patch.set_alpha(0.0)

    # Left: Universal Gravitational Potential Energy Ug = -GMm / r
    style_ax(ax1, "Universal Gravity Well: U_g(r) = -GMm / r", "Center-to-Center Distance r (in R_E)", "Potential Energy U_g")
    r = np.linspace(1.0, 5.0, 300)
    u = -10.0 / r
    ax1.axhline(0, color=SLATE, lw=1.6, ls="--", zorder=3)
    ax1.plot(r, u, color=BLUE, lw=3.0, zorder=5)
    ax1.fill_between(r, u, 0, color=BLUE, alpha=0.14, zorder=2)
    ax1.scatter([1.0, 2.0], [-10.0, -5.0], color=AMBER, s=65, zorder=6)
    badge(ax1, 3.6, 1.35, "U_g = 0 at r → ∞ (unbound reference)", CARD_BG["slate"], SLATE, fontsize=8.4)
    ax1.annotate(
        "Moving farther increases U_g\n(becomes less negative)",
        xy=(2.0, -5.0), xytext=(3.35, -7.8),
        color=DARK_TEXT, fontsize=8.4, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.33", fc=CARD_BG["amber"], ec=AMBER, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    ax1.set_xlim(0.85, 5.15)
    ax1.set_ylim(-11.5, 2.8)
    ax1.set_xticks([1, 2, 3, 4, 5])
    ax1.set_xticklabels(["1 R_E", "2 R_E", "3 R_E", "4 R_E", "5 R_E"])

    # Right: Elastic Potential Energy Us = 1/2 k (Δx)^2
    style_ax(ax2, "Elastic Potential Energy: U_s = ½ k (Δx)²", "Displacement from Equilibrium Δx", "Elastic PE U_s")
    x = np.linspace(-2.2, 2.2, 300)
    us = 2.0 * x ** 2
    ax2.plot(x, us, color=TEAL, lw=3.0, zorder=5)
    ax2.fill_between(x, 0, us, color=TEAL, alpha=0.16, zorder=2)
    ax2.axvline(0, color=SLATE, lw=1.3, ls="--", zorder=3)
    ax2.scatter([-1.5, 0, 1.5], [4.5, 0, 4.5], color=PURPLE, s=60, zorder=6)
    badge(ax2, -1.35, 8.6, "Compressed (Δx < 0)\nU_s > 0", CARD_BG["teal"], TEAL, fontsize=8.5)
    badge(ax2, 1.35, 8.6, "Stretched (Δx > 0)\nU_s > 0", CARD_BG["teal"], TEAL, fontsize=8.5)
    badge(ax2, 0.0, 2.3, "Equilibrium\nU_s = 0", CARD_BG["purple"], PURPLE, fontsize=8.4)
    ax2.set_xlim(-2.4, 2.4)
    ax2.set_ylim(-0.5, 11.2)
    ax2.set_xticks([-2, -1, 0, 1, 2])
    ax2.set_xticklabels(["-2A", "-A", "0", "+A", "+2A"])

    fig.tight_layout()
    save_fig(fig, "unit3_universal_potential_energy.png")


# -----------------------------------------------------------------------------
# 8. unit3_energy_bar_charts.png (Topic 3.4: AP Physics 1 LOL Energy Bar Charts)
# -----------------------------------------------------------------------------
def gen_unit3_energy_bar_charts():
    fig, axes = plt.subplots(1, 3, figsize=(12.2, 4.4), dpi=220)
    fig.patch.set_alpha(0.0)

    cats = ["K", "U_g", "E_th", "E_tot"]
    bar_colors = [BLUE, GREEN, RED, PURPLE]

    panels = [
        ("1. Top of Frictionless Ramp\n(v = 0, y = h)", [0, 4, 0, 4], "K_i = 0, U_g,i = mgh"),
        ("2. Bottom of Frictionless Ramp\n(v = √2gh, y = 0)", [4, 0, 0, 4], "E_mech constant (W_ext = 0)"),
        ("3. Bottom of Rough Ramp\n(With Friction Dissipation)", [2.6, 0, 1.4, 4], "K_f + ΔE_thermal = mgh"),
    ]
    for ax, (title, vals, note) in zip(axes, panels):
        style_ax(ax, title, "", "Energy (units of ¼ mgh)")
        bars = ax.bar(cats, vals, width=0.55, color=bar_colors, edgecolor=DARK_TEXT, lw=1.3, alpha=0.88, zorder=4)
        for bar, val in zip(bars, vals):
            if val > 0:
                ax.text(
                    bar.get_x() + bar.get_width() / 2, val + 0.14, f"{val:g}",
                    ha="center", va="bottom", color=SLATE, fontsize=9.2, fontweight="bold",
                )
        ax.axhline(4.0, color=PURPLE, ls="--", lw=1.3, alpha=0.65)
        ax.set_ylim(0, 5.6)
        badge(ax, 1.5, 5.0, note, CARD_BG["slate"], SLATE, fontsize=8.4)

    fig.suptitle(
        "Energy Bar Charts (Block–Earth–Surface System): Mechanical Energy Conservation vs. Friction",
        color=SLATE, fontsize=11.8, fontweight="bold", y=1.02,
    )
    fig.tight_layout()
    save_fig(fig, "unit3_energy_bar_charts.png")


# -----------------------------------------------------------------------------
# 9. unit4_impulse_force_time.png (Topic 4.2: F(t) Airbag vs Hard Crash & p(t))
# -----------------------------------------------------------------------------
def gen_unit4_impulse_force_time():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.5), dpi=220, gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.patch.set_alpha(0.0)

    # Left: Same Impulse J, different Δt
    style_ax(ax1, "Force vs. Time: Same Impulse J = Δp, Different Δt", "Time t (ms)", "Net Force Magnitude F (kN)")
    t = np.linspace(0, 120, 400)
    # Hard crash: tall narrow Gaussian centered at t=22, sigma=5 -> area ~ 100 * sqrt(2pi) * 5
    f_hard = 120 * np.exp(-0.5 * ((t - 22) / 5.5) ** 2)
    # Airbag: 3x wider, 1/3 peak -> exact same area!
    f_air = 40 * np.exp(-0.5 * ((t - 68) / 16.5) ** 2)

    ax1.plot(t, f_hard, color=RED, lw=2.8, zorder=5, label="Hard Impact (short Δt, high F_avg)")
    ax1.fill_between(t, 0, f_hard, color=RED, alpha=0.22, zorder=3)
    ax1.plot(t, f_air, color=TEAL, lw=2.8, zorder=5, label="Airbag / Crumple Zone (long Δt, low F_avg)")
    ax1.fill_between(t, 0, f_air, color=TEAL, alpha=0.22, zorder=3)

    ax1.annotate(
        "High Peak Force\n(Short Δt)",
        xy=(22, 120), xytext=(48, 114),
        color=DARK_TEXT, fontsize=8.5, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.33", fc=CARD_BG["red"], ec=RED, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    ax1.annotate(
        "Same Shaded Area J = Δp\n3× Longer Δt → ⅓ Peak Force!",
        xy=(68, 40), xytext=(82, 76),
        color=DARK_TEXT, fontsize=8.5, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.33", fc=CARD_BG["teal"], ec=TEAL, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    ax1.set_xlim(0, 120)
    ax1.set_ylim(0, 168)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.2)

    # Right: p(t) slope = F_net
    style_ax(ax2, "Momentum vs. Time: Slope = F_net", "Time t (s)", "Momentum p (kg·m/s)")
    tp = np.array([0, 1, 3, 5])
    pp = np.array([4, 4, 16, 16])
    ax2.plot(tp, pp, color=BLUE, lw=3.0, zorder=5)
    ax2.scatter([1, 3], [4, 16], color=AMBER, s=65, zorder=6)
    ax2.plot([1, 3, 3], [4, 4, 16], color=AMBER, ls=":", lw=1.8)
    badge(ax2, 0.70, 9.2, "Slope = 0\nF_net = 0", CARD_BG["slate"], SLATE, fontsize=8.2)
    badge(ax2, 2.4, 18.8, "Slope = Δp/Δt = +6 N = F_net", CARD_BG["amber"], AMBER, fontsize=8.5)
    badge(ax2, 3.85, 9.5, "Δp = +12\nover Δt = 2 s", CARD_BG["blue"], BLUE, fontsize=8.3)
    ax2.set_xlim(0, 5.2)
    ax2.set_ylim(0, 22)

    fig.tight_layout()
    save_fig(fig, "unit4_impulse_force_time.png")


# -----------------------------------------------------------------------------
# 10. unit5_rotational_inertia.png (Topic 5.4: Shapes + Parallel-Axis Theorem)
# -----------------------------------------------------------------------------
def gen_unit5_rotational_inertia():
    fig, ax = plt.subplots(figsize=(12.0, 5.2), dpi=220)
    ax.set_xlim(0, 12.0)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(6.0, 4.92, "Rotational Inertia (I): Mass Distribution & Parallel-Axis Theorem",
            ha="center", va="center", color=SLATE, fontsize=13, fontweight="bold")

    # Left section: 4 standard shapes ordered by I
    draw_card(ax, 0.25, 0.35, 7.15, 4.15, fc=CARD_BG["slate"], ec=GRID_SLATE, pad=0.08, lw=1.6, ls="--", zorder=1)
    ax.text(3.82, 4.25, "Same Mass M & Radius R: Mass Farther from Axis ⇒ Larger I",
            ha="center", va="center", color=DARK_TEXT, fontsize=10, fontweight="bold", zorder=4)

    shapes = [
        (0.55, "Hollow Hoop", "I = MR²", "All mass at r = R\n(Hardest to spin)", CARD_BG["red"], RED, "hoop"),
        (2.30, "Solid Disk", "I = ½ MR²", "Mass spread\n0 → R", CARD_BG["amber"], AMBER, "disk"),
        (4.05, "Solid Sphere", "I = ⅖ MR²", "More mass near\n3D center", CARD_BG["green"], GREEN, "sphere"),
        (5.80, "Thin Rod (CM)", "I = 1/12 ML²", "Axis through\ncenter", CARD_BG["blue"], BLUE, "rod"),
    ]
    for sx, name, formula, desc, fc, ec, kind in shapes:
        draw_card(ax, sx, 0.60, 1.50, 3.30, fc=fc, ec=ec, pad=0.05, lw=1.8, zorder=3)
        cx, cy = sx + 0.75, 2.75
        if kind == "hoop":
            ax.add_patch(Circle((cx, cy), 0.46, fill=False, ec=ec, lw=6.5, zorder=5))
            ax.scatter([cx], [cy], color=DARK_TEXT, s=26, zorder=6)
        elif kind == "disk":
            ax.add_patch(Circle((cx, cy), 0.46, fc=ec, ec=DARK_TEXT, alpha=0.45, lw=2.0, zorder=5))
            ax.scatter([cx], [cy], color=DARK_TEXT, s=26, zorder=6)
        elif kind == "sphere":
            ax.add_patch(Circle((cx, cy), 0.46, fc=ec, ec=DARK_TEXT, alpha=0.38, lw=2.0, zorder=5))
            ax.add_patch(Wedge((cx, cy), 0.46, 200, 340, fc=ec, alpha=0.25, zorder=5))
            ax.plot([cx - 0.46, cx + 0.46], [cy, cy], color=DARK_TEXT, ls=":", lw=1.2, zorder=6)
            ax.scatter([cx], [cy], color=DARK_TEXT, s=26, zorder=7)
        elif kind == "rod":
            ax.add_patch(Rectangle((cx - 0.56, cy - 0.10), 1.12, 0.20, fc=ec, ec=DARK_TEXT, alpha=0.65, lw=1.6, zorder=5))
            ax.plot([cx, cx], [cy - 0.44, cy + 0.44], color=DARK_TEXT, ls="--", lw=1.6, zorder=6)
            ax.scatter([cx], [cy], color=DARK_TEXT, s=26, zorder=7)
        ax.text(cx, 3.60, name, ha="center", va="center", color=DARK_TEXT, fontsize=9.2, fontweight="bold", zorder=6)
        ax.text(cx, 1.85, formula, ha="center", va="center", color=ec, fontsize=10.5, fontweight="bold", zorder=6)
        ax.text(cx, 1.15, desc, ha="center", va="center", color=MUTED_DARK, fontsize=8.0, zorder=6)

    # Right section: Parallel-Axis Theorem
    draw_card(ax, 7.75, 0.35, 4.00, 4.15, fc=CARD_BG["purple"], ec=PURPLE, pad=0.08, lw=1.9, zorder=2)
    ax.text(9.75, 4.22, "Parallel-Axis Theorem", ha="center", va="center", color=DARK_TEXT, fontsize=10.5, fontweight="bold", zorder=5)
    ax.text(9.75, 3.82, "I' = I_cm + M d²", ha="center", va="center", color=PURPLE, fontsize=12.5, fontweight="bold", zorder=5)

    # Draw rod with CM axis and parallel axis at end
    ax.add_patch(Rectangle((8.45, 2.15), 2.70, 0.32, fc="#ffffff", ec=DARK_TEXT, lw=1.8, zorder=4))
    # CM axis
    ax.plot([9.80, 9.80], [1.45, 3.12], color=GREEN, ls="--", lw=2.2, zorder=5)
    ax.scatter([9.80], [2.31], color=GREEN, s=55, zorder=6)
    ax.text(10.35, 3.22, "CM Axis\n(I_cm min)", ha="center", va="bottom", color=GREEN, fontsize=8.4, fontweight="bold", zorder=6)
    # Parallel axis at left end (d = L/2)
    ax.plot([8.45, 8.45], [1.45, 3.12], color=RED, ls="--", lw=2.2, zorder=5)
    ax.scatter([8.45], [2.31], color=RED, s=55, zorder=6)
    ax.text(8.45, 3.22, "New Axis\n(I')", ha="center", va="bottom", color=RED, fontsize=8.4, fontweight="bold", zorder=6)
    # Distance d double arrow
    ax.annotate("", xy=(9.77, 1.72), xytext=(8.48, 1.72),
                arrowprops=dict(arrowstyle="<->", color=DARK_TEXT, lw=1.8, shrinkA=0, shrinkB=0), zorder=6)
    ax.text(9.12, 1.50, "d = L/2", ha="center", va="top", color=DARK_TEXT, fontsize=8.8, fontweight="bold", zorder=6)

    # Concrete rod example box
    draw_card(ax, 8.05, 0.56, 3.40, 0.72, fc="#ffffff", ec=PURPLE, pad=0.04, lw=1.3, zorder=5)
    ax.text(9.75, 0.92, "Rod about end:\nI' = 1/12 ML² + M(L/2)² = ⅓ ML²",
            ha="center", va="center", color=DARK_TEXT, fontsize=8.6, fontweight="bold", zorder=6)

    save_fig(fig, "unit5_rotational_inertia.png")


# -----------------------------------------------------------------------------
# 11. unit6_torque_work_graph.png (Topic 6.2: Rotational Work = Area under τ(θ))
# -----------------------------------------------------------------------------
def gen_unit6_torque_work_graph():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.3), dpi=220)
    fig.patch.set_alpha(0.0)

    # Left: Constant torque
    style_ax(ax1, "Constant Torque: W = τ Δθ", "Angular Position θ (rad)", "Torque τ (N·m)")
    ax1.plot([0, 4.0], [6.0, 6.0], color=BLUE, lw=3.0, zorder=5)
    ax1.fill_between([0, 4.0], 0, 6.0, color=BLUE, alpha=0.22, zorder=2)
    badge(ax1, 2.0, 3.0, "Shaded Area\nW = (6 N·m)(4 rad)\n= +24 J = ΔK_rot", CARD_BG["blue_strong"], BLUE, fontsize=8.8)
    ax1.set_xlim(0, 4.5)
    ax1.set_ylim(0, 8.2)

    # Right: Linearly varying torque
    style_ax(ax2, "Varying Torque: Area = Rotational Work", "Angular Position θ (rad)", "Torque τ (N·m)")
    th = np.array([0, 2.0, 5.0])
    tq = np.array([2.0, 8.0, 8.0])
    ax2.plot(th, tq, color=TEAL, lw=3.0, zorder=5)
    ax2.fill_between([0, 2.0], [0, 0], [2.0, 8.0], color=AMBER, alpha=0.24, zorder=2)
    ax2.fill_between([2.0, 5.0], [0, 0], [8.0, 8.0], color=TEAL, alpha=0.22, zorder=2)
    ax2.axvline(2.0, color=SLATE, ls="--", lw=1.4)
    badge(ax2, 1.0, 2.2, "Trapezoid\n10 J", CARD_BG["amber"], AMBER, fontsize=8.5)
    badge(ax2, 3.5, 4.0, "Rectangle\n(8)(3) = 24 J", CARD_BG["teal"], TEAL, fontsize=8.6)
    badge(ax2, 2.6, 9.6, "Total W_rot = 10 + 24 = 34 J = ½Iω_f² - ½Iω_0²", CARD_BG["purple"], PURPLE, fontsize=8.6)
    ax2.set_xlim(0, 5.4)
    ax2.set_ylim(0, 11.2)

    fig.tight_layout()
    save_fig(fig, "unit6_torque_work_graph.png")


# -----------------------------------------------------------------------------
# 12. unit6_angular_impulse_graph.png (Topic 6.3: τ(t) Area = ΔL, L(t) Slope = τ)
# -----------------------------------------------------------------------------
def gen_unit6_angular_impulse_graph():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.3), dpi=220)
    fig.patch.set_alpha(0.0)

    # Left: τ(t)
    style_ax(ax1, "Net Torque vs. Time: Area = Angular Impulse ΔL", "Time t (s)", "Net External Torque τ (N·m)")
    ax1.plot([0, 3.0], [4.0, 4.0], color=ORANGE, lw=3.0, zorder=5)
    ax1.fill_between([0, 3.0], 0, 4.0, color=ORANGE, alpha=0.22, zorder=2)
    ax1.plot([3.0, 5.0], [0.0, 0.0], color=ORANGE, lw=3.0, zorder=5)
    ax1.plot([3.0, 3.0], [0.0, 4.0], color=ORANGE, lw=1.6, ls="--")
    badge(ax1, 1.5, 2.0, "Area = τ Δt\n= (4)(3) = +12 N·m·s\n= ΔL", CARD_BG["amber"], AMBER, fontsize=8.6)
    badge(ax1, 4.1, 1.5, "τ = 0 ⇒\nL constant", CARD_BG["slate"], SLATE, fontsize=8.4)
    ax1.set_xlim(0, 5.2)
    ax1.set_ylim(-0.3, 5.6)

    # Right: L(t)
    style_ax(ax2, "Angular Momentum vs. Time: Slope = τ_net", "Time t (s)", "Angular Momentum L (kg·m²/s)")
    ax2.plot([0, 3.0, 5.0], [2.0, 14.0, 14.0], color=PURPLE, lw=3.0, zorder=5)
    ax2.scatter([0, 3.0], [2.0, 14.0], color=PURPLE, s=60, zorder=6)
    ax2.plot([0, 3.0, 3.0], [2.0, 2.0, 14.0], color=GREEN, ls=":", lw=1.8)
    ax2.annotate(
        "Slope = ΔL / Δt\n= 12 / 3 = +4 N·m = τ_net",
        xy=(1.5, 8.0), xytext=(1.35, 14.5),
        color=DARK_TEXT, fontsize=8.4, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc=CARD_BG["purple"], ec=PURPLE, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    badge(ax2, 4.1, 11.2, "Slope = 0\n(τ_net = 0)", CARD_BG["green"], GREEN, fontsize=8.4)
    ax2.set_xlim(0, 5.2)
    ax2.set_ylim(0, 18.2)

    fig.tight_layout()
    save_fig(fig, "unit6_angular_impulse_graph.png")


# -----------------------------------------------------------------------------
# 13. unit6_ramp_race.png (Topic 6.5: Ice Block vs Solid Disk vs Hollow Hoop)
# -----------------------------------------------------------------------------
def gen_unit6_ramp_race():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=220, gridspec_kw={"width_ratios": [1.15, 1.15]})
    fig.patch.set_alpha(0.0)

    # Left: Ramp schematic showing race finish order
    ax1.set_xlim(0, 6.2)
    ax1.set_ylim(0, 4.5)
    ax1.axis("off")
    ax1.text(3.1, 4.25, "Ramp Race from Same Height h", ha="center", va="center", color=SLATE, fontsize=11, fontweight="bold")
    # Draw ramp triangle
    ramp = Polygon([[0.5, 0.7], [5.7, 0.7], [0.5, 3.4]], fc=CARD_BG["slate"], ec=SLATE, lw=2.0, zorder=2)
    ax1.add_patch(ramp)
    ax1.text(0.88, 0.92, "θ", color=SLATE, fontsize=11, fontweight="bold")
    # 3 racers at positions along slope (slope vector from (0.5,3.4) to (5.7,0.7))
    def slope_pt(frac, lift=0.28):
        x = 0.5 + frac * 5.2
        y = 3.4 - frac * 2.7
        # normal to slope
        L = np.hypot(5.2, 2.7)
        nx, ny = 2.7 / L, 5.2 / L
        return x + nx * lift, y + ny * lift

    # 3rd: Hoop (back)
    hx, hy = slope_pt(0.28, 0.30)
    ax1.add_patch(Circle((hx, hy), 0.28, fill=False, ec=RED, lw=4.5, zorder=5))
    badge(ax1, 2.35, 3.72, "3rd: Hollow Hoop\na = ½ g sinθ", CARD_BG["red"], RED, fontsize=8.3)
    draw_arrow(ax1, (2.25, 3.36), (hx + 0.16, hy + 0.24), color=RED, lw=1.6)

    # 2nd: Solid Disk (middle)
    dx, dy = slope_pt(0.56, 0.30)
    ax1.add_patch(Circle((dx, dy), 0.28, fc=AMBER, ec=DARK_TEXT, alpha=0.75, lw=1.8, zorder=5))
    badge(ax1, 4.25, 3.12, "2nd: Solid Disk\na = ⅔ g sinθ", CARD_BG["amber"], AMBER, fontsize=8.3)
    draw_arrow(ax1, (3.95, 2.76), (dx + 0.16, dy + 0.24), color=AMBER, lw=1.6)

    # 1st: Frictionless Ice Block (front!)
    bx, by = slope_pt(0.84, 0.24)
    draw_card(ax1, bx - 0.26, by - 0.18, 0.52, 0.36, fc=CARD_BG["blue_strong"], ec=BLUE, pad=0.02, lw=2.0, radius=0.05, zorder=5)
    badge(ax1, 5.20, 2.22, "1st: Ice Block\na = g sinθ", CARD_BG["blue_strong"], BLUE, fontsize=8.3)
    draw_arrow(ax1, (5.10, 1.86), (bx + 0.06, by + 0.22), color=BLUE, lw=1.6)

    # Right: Stacked horizontal bar chart of mgh energy split
    style_ax(ax2, "How mgh Splits at the Bottom", "Fraction of Initial Potential Energy mgh (%)", "")
    racers = ["Hollow Hoop\n(I = MR²)", "Solid Disk\n(I = ½MR²)", "Ice Block\n(No Rotation)"]
    k_trans = np.array([50.0, 66.7, 100.0])
    k_rot = np.array([50.0, 33.3, 0.0])
    y_pos = np.arange(len(racers))

    ax2.barh(y_pos, k_trans, height=0.52, color=BLUE, edgecolor=DARK_TEXT, lw=1.3, alpha=0.88, label="Translational K_trans (drives forward speed)", zorder=4)
    ax2.barh(y_pos, k_rot, left=k_trans, height=0.52, color=PURPLE, edgecolor=DARK_TEXT, lw=1.3, alpha=0.85, label="Rotational K_rot (energy invested in spin)", zorder=4)

    for i, (kt, kr) in enumerate(zip(k_trans, k_rot)):
        ax2.text(kt / 2, i, f"{kt:.0f}% K_trans", ha="center", va="center", color="#ffffff", fontsize=8.8, fontweight="bold", zorder=6)
        if kr > 0:
            ax2.text(kt + kr / 2, i, f"{kr:.0f}% K_rot", ha="center", va="center", color="#ffffff", fontsize=8.5, fontweight="bold", zorder=6)

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(racers, color=SLATE, fontsize=9, fontweight="bold")
    ax2.set_xlim(0, 105)
    ax2.set_ylim(-0.6, 3.2)
    ax2.legend(loc="upper center", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.3)

    fig.tight_layout()
    save_fig(fig, "unit6_ramp_race.png")


# -----------------------------------------------------------------------------
# 14. unit7_shm_kinematics_graphs.png (Topic 7.3: Synchronized x(t), v(t), a(t))
# -----------------------------------------------------------------------------
def gen_unit7_shm_kinematics_graphs():
    fig, axes = plt.subplots(3, 1, figsize=(11.2, 6.2), dpi=220, sharex=True)
    fig.patch.set_alpha(0.0)

    t = np.linspace(0, 1.0, 400)  # in units of Period T
    w = 2 * np.pi
    x = np.cos(w * t)
    v = -np.sin(w * t)
    a = -np.cos(w * t)

    phase_ticks = [0.0, 0.25, 0.50, 0.75, 1.0]
    phase_labels = ["0\n(Turning +A)", "T/4\n(Equilibrium)", "T/2\n(Turning -A)", "3T/4\n(Equilibrium)", "T\n(Turning +A)"]

    specs = [
        (axes[0], x, BLUE, "x(t) = A cos(2π f t)", "Position x", ["+A", "0", "-A"]),
        (axes[1], v, TEAL, "v(t) = -v_max sin(2π f t)   [90° ahead of x]", "Velocity v", ["+v_max", "0", "-v_max"]),
        (axes[2], a, RED, "a(t) = -a_max cos(2π f t) = -(k/m) x(t)   [opposite sign to x]", "Accel a", ["+a_max", "0", "-a_max"]),
    ]

    for ax, y, col, label, ylab, ytick_lbls in specs:
        style_ax(ax, "", "", ylab)
        ax.axhline(0, color=SLATE, lw=1.2, zorder=2)
        for pt in phase_ticks:
            ax.axvline(pt, color=GRID_SLATE, ls=":", lw=1.2, alpha=0.75, zorder=1)
        ax.plot(t, y, color=col, lw=2.8, zorder=4)
        ax.set_yticks([1, 0, -1])
        ax.set_yticklabels(ytick_lbls, fontsize=8.5, fontweight="bold")
        ax.set_ylim(-1.42, 1.48)
        badge(ax, 0.50, 1.24, label, CARD_BG["slate"], col, fontsize=8.6)

    # Highlight key turning point & equilibrium markers
    axes[0].scatter([0, 0.5, 1.0], [1, -1, 1], color=BLUE, s=48, zorder=6)
    axes[1].scatter([0.25, 0.75], [-1, 1], color=TEAL, s=48, zorder=6)
    axes[2].scatter([0, 0.5, 1.0], [-1, 1, -1], color=RED, s=48, zorder=6)

    axes[2].set_xticks(phase_ticks)
    axes[2].set_xticklabels(phase_labels, fontsize=8.8, fontweight="bold")
    axes[2].set_xlabel("Time (in fractions of Period T)", color=SLATE, fontsize=9.5, fontweight="bold")

    fig.suptitle(
        "Simple Harmonic Motion: Synchronized Position, Velocity, and Acceleration Graphs",
        color=SLATE, fontsize=12, fontweight="bold", y=1.01,
    )
    fig.tight_layout()
    save_fig(fig, "unit7_shm_kinematics_graphs.png")


# -----------------------------------------------------------------------------
# 15. unit7_shm_energy_graph.png (Topic 7.4: U_s, K, E_tot vs x + Mass Doubling)
# -----------------------------------------------------------------------------
def gen_unit7_shm_energy_graph():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.6), dpi=220, gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_alpha(0.0)

    # Left: Parabolic U_s(x), K(x), constant E_tot
    style_ax(ax1, "SHM Energy vs. Position x", "Position x", "Energy")
    x = np.linspace(-1.0, 1.0, 300)
    u = x ** 2
    k = 1.0 - x ** 2
    e_tot = np.ones_like(x)

    ax1.plot(x, u, color=GREEN, lw=2.8, label="Elastic PE: U_s = ½ k x²", zorder=5)
    ax1.plot(x, k, color=BLUE, lw=2.8, label="Kinetic: K = ½ m v²", zorder=5)
    ax1.plot(x, e_tot, color=PURPLE, lw=2.6, ls="--", label="Total: E_tot = ½ k A² = const", zorder=6)
    ax1.plot([0, 0], [0, 1.04], color=GRID_SLATE, ls=":", lw=1.3, zorder=2)
    ax1.scatter([-1, 0, 1], [1, 1, 1], color=PURPLE, s=50, zorder=7)
    badge(ax1, 0.0, 0.18, "At x = 0:\nU_s = 0, K = max", CARD_BG["blue"], BLUE, fontsize=8.1)
    ax1.annotate(
        "At x = -A:\nK = 0, U_s = max",
        xy=(-1.0, 1.0), xytext=(-0.62, 0.82),
        color=DARK_TEXT, fontsize=8.0, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc=CARD_BG["green"], ec=GREEN, lw=1.5),
        arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.6, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    ax1.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax1.set_xticklabels(["-A", "-A/2", "0", "+A/2", "+A"])
    ax1.set_yticks([0, 0.5, 1.0])
    ax1.set_yticklabels(["0", "½ E", "½ kA²"])
    ax1.set_xlim(-1.12, 1.12)
    ax1.set_ylim(-0.08, 1.56)
    ax1.legend(loc="upper center", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.2)

    # Right: AP Worked Example — Doubling mass m -> 2m at fixed amplitude A
    style_ax(ax2, "AP Check: Doubling Mass (m → 2m) at Fixed A", "Quantity", "Ratio (New / Original)")
    items = ["Total E\n(½kA²)", "Max K\n(½kA²)", "Max Speed\nv_max", "Period T\n(2π√m/k)"]
    ratios = [1.0, 1.0, 1.0 / np.sqrt(2), np.sqrt(2)]
    cols = [PURPLE, BLUE, RED, AMBER]
    bars = ax2.bar(items, ratios, width=0.52, color=cols, edgecolor=DARK_TEXT, lw=1.3, alpha=0.88, zorder=4)
    ax2.axhline(1.0, color=SLATE, ls="--", lw=1.4, zorder=2)
    lbls = ["1.0×\n(Same)", "1.0×\n(Same)", "0.71×\n(1/√2)", "1.41×\n(√2)"]
    for bar, val, lb in zip(bars, ratios, lbls):
        ax2.text(bar.get_x() + bar.get_width() / 2, val + 0.04, lb,
                 ha="center", va="bottom", color=SLATE, fontsize=8.4, fontweight="bold")
    ax2.set_ylim(0, 1.82)

    fig.tight_layout()
    save_fig(fig, "unit7_shm_energy_graph.png")


# -----------------------------------------------------------------------------
# 16. unit8_pressure_depth_graph.png (Topic 8.2: P = P0 + rho g h)
# -----------------------------------------------------------------------------
def gen_unit8_pressure_depth_graph():
    fig, ax = plt.subplots(figsize=(10.2, 4.7), dpi=220)
    style_ax(
        ax,
        "Hydrostatic Pressure vs. Depth: P(h) = P₀ + ρ g h",
        "Depth Below Fluid Surface h (m)",
        "Absolute Pressure P (kPa)",
    )
    h = np.linspace(0, 10, 200)
    p0 = 101.3  # kPa
    p_water = p0 + 1.0 * 9.8 * h       # 1000 kg/m^3 -> 9.8 kPa/m
    p_brine = p0 + 1.4 * 9.8 * h       # 1400 kg/m^3 -> 13.72 kPa/m
    p_oil = p0 + 0.75 * 9.8 * h        # 750 kg/m^3 -> 7.35 kPa/m

    ax.plot(h, p_brine, color=PURPLE, lw=2.8, label="Dense Liquid (ρ = 1400 kg/m³): steeper slope ρg", zorder=5)
    ax.plot(h, p_water, color=BLUE, lw=3.0, label="Water (ρ = 1000 kg/m³): slope = 9.8 kPa/m", zorder=5)
    ax.plot(h, p_oil, color=AMBER, lw=2.8, label="Oil (ρ = 750 kg/m³): shallower slope ρg", zorder=5)
    ax.axhline(p0, color=SLATE, ls="--", lw=1.5, zorder=3)
    ax.scatter([0], [p0], color=RED, s=75, zorder=7)

    ax.annotate(
        "Vertical Intercept = P₀\n(Atmospheric Pressure ≈ 101 kPa)",
        xy=(0, p0), xytext=(2.7, 62),
        color=DARK_TEXT, fontsize=8.6, fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.33", fc=CARD_BG["red"], ec=RED, lw=1.6),
        arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.8, shrinkA=0, shrinkB=5),
        zorder=8,
    )
    badge(ax, 7.6, 128, "Gauge Pressure\nP_gauge = P - P₀ = ρgh", CARD_BG["blue"], BLUE, fontsize=8.6)
    draw_arrow(ax, (6.0, p0 + 2), (6.0, p0 + 9.8 * 6 - 2), color=BLUE, lw=2.0)

    ax.set_xlim(-0.3, 10.4)
    ax.set_ylim(40, 275)
    ax.legend(loc="upper left", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.4)
    save_fig(fig, "unit8_pressure_depth_graph.png")


# -----------------------------------------------------------------------------
# 17. unit8_torricelli_linearization.png (Topic 8.4: FRQ 3 Lab v vs h -> v^2 vs h)
# -----------------------------------------------------------------------------
def gen_unit8_torricelli_linearization():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.5), dpi=220)
    fig.patch.set_alpha(0.0)

    g = 9.8
    h_curve = np.linspace(0, 1.0, 250)
    h_pts = np.array([0.10, 0.25, 0.45, 0.65, 0.85, 1.00])
    v_pts = np.sqrt(2 * g * h_pts)

    # Left: Raw curved plot v vs h
    style_ax(ax1, "Raw Data: v = √(2gh)  (Curved)", "Depth Below Surface h (m)", "Exit Speed v (m/s)")
    ax1.plot(h_curve, np.sqrt(2 * g * h_curve), color=AMBER, lw=2.8, zorder=4, label="v = √(2gh)")
    ax1.scatter(h_pts, v_pts, color=RED, s=55, zorder=6, label="Lab Measurements")
    badge(ax1, 0.56, 1.35, "Nonlinear curve:\nslope is not constant!", CARD_BG["amber"], AMBER, fontsize=8.6)
    ax1.set_xlim(0, 1.08)
    ax1.set_ylim(0, 5.4)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.5)

    # Right: Linearized plot v^2 vs h
    style_ax(ax2, "Linearized Lab Graph: v² = (2g) h", "Depth Below Surface h (m)", "Squared Exit Speed v² (m²/s²)")
    ax2.plot(h_curve, 2 * g * h_curve, color=GREEN, lw=2.8, zorder=4, label="Best-Fit Line: v² = (2g) h")
    ax2.scatter(h_pts, v_pts ** 2, color=BLUE, s=55, zorder=6, label="Linearized Points (h, v²)")
    ax2.plot([0.25, 0.85, 0.85], [2 * g * 0.25, 2 * g * 0.25, 2 * g * 0.85], color=PURPLE, ls=":", lw=1.9)
    badge(ax2, 0.40, 18.2, "Slope = Δ(v²)/Δh = 2g ≈ 19.6 m/s²\n⇒ g = Slope / 2", CARD_BG["green"], GREEN, fontsize=8.5)
    ax2.set_xlim(0, 1.08)
    ax2.set_ylim(0, 23.0)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.0, edgecolor=SLATE, labelcolor=SLATE, fontsize=8.5)

    fig.suptitle(
        "AP Physics 1 Experimental Design (FRQ 3): Linearizing Torricelli's Theorem",
        color=SLATE, fontsize=11.8, fontweight="bold", y=1.02,
    )
    fig.tight_layout()
    save_fig(fig, "unit8_torricelli_linearization.png")


if __name__ == "__main__":
    generators = [
        gen_unit1_motion_graphs,
        gen_unit2_gravity_inverse_square,
        gen_unit2_friction_graph,
        gen_unit2_hookes_law_graph,
        gen_unit3_kinetic_energy_scaling,
        gen_unit3_work_force_position,
        gen_unit3_universal_potential_energy,
        gen_unit3_energy_bar_charts,
        gen_unit4_impulse_force_time,
        gen_unit5_rotational_inertia,
        gen_unit6_torque_work_graph,
        gen_unit6_angular_impulse_graph,
        gen_unit6_ramp_race,
        gen_unit7_shm_kinematics_graphs,
        gen_unit7_shm_energy_graph,
        gen_unit8_pressure_depth_graph,
        gen_unit8_torricelli_linearization,
    ]
    for fn in generators:
        fn()
        print("Generated:", fn.__name__)
    print(f"Done! {len(generators)} diagrams saved to {OUT_DIR}")
