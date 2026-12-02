"""Build the SVG and PNG figures for the recursive-compression teaching post."""

from pathlib import Path

import matplotlib as mpl
import numpy as np

mpl.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
ASSETS.mkdir(exist_ok=True)

INK = "#302c35"
MUTED = "#6f6572"
BEIGE = "#f4ead9"
PANEL = "#fffaf2"
PINK = "#e87ea1"
PINK_DARK = "#ad4d73"
CYAN = "#22b8c7"
CYAN_DARK = "#087f8d"
BABY_BLUE = "#a9dcef"
BABY_DARK = "#4d94b5"
BORDER = "#d7c7b3"
WHITE = "#fffdf8"

mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.edgecolor": BORDER,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": WHITE,
        "axes.facecolor": WHITE,
        "svg.fonttype": "none",
        "savefig.facecolor": WHITE,
    }
)


def save(fig, name):
    fig.savefig(ASSETS / f"{name}.svg", bbox_inches="tight", pad_inches=0.25)
    fig.savefig(ASSETS / f"{name}.png", dpi=180, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def headline(fig, title, subtitle):
    fig.text(0.06, 0.965, title, fontsize=19, weight="bold", va="top")
    fig.text(0.06, 0.905, subtitle, fontsize=10.5, color=MUTED, va="top")


def note(fig, text):
    fig.text(0.06, 0.028, text, fontsize=9, color=MUTED, va="bottom")


def concept_canvas(title, subtitle, size=(9.4, 5.4)):
    fig = plt.figure(figsize=size)
    headline(fig, title, subtitle)
    ax = fig.add_axes([0.055, 0.12, 0.89, 0.72])
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")
    return fig, ax


def rounded_box(ax, x, y, width, height, facecolor, edgecolor=BORDER, linewidth=1.3):
    box = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        fc=facecolor,
        ec=edgecolor,
        lw=linewidth,
    )
    ax.add_patch(box)
    return box


def labeled_box(ax, x, y, width, height, title, body, facecolor, title_color=INK):
    rounded_box(ax, x, y, width, height, facecolor)
    ax.text(x + width / 2, y + height * 0.64, title, ha="center", va="center", fontsize=12, weight="bold", color=title_color)
    ax.text(x + width / 2, y + height * 0.31, body, ha="center", va="center", fontsize=9.3, color=MUTED)


def arrow(ax, start, end, color=CYAN_DARK, linewidth=1.7, style="-|>", connectionstyle="arc3,rad=0"):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle=style,
            mutation_scale=15,
            color=color,
            lw=linewidth,
            connectionstyle=connectionstyle,
        )
    )


def fig_exact_accumulation():
    fig, ax = concept_canvas(
        "Exact accumulation sharpens without forgetting",
        "In the ideal linear-Gaussian case, every new block adds precision; nothing has to be thrown away to make room.",
    )
    ellipses = [
        (0.72, 0.56, BEIGE, BORDER, "prior"),
        (0.54, 0.42, BABY_BLUE, BABY_DARK, "+ task 1"),
        (0.38, 0.30, CYAN, CYAN_DARK, "+ task 2"),
        (0.25, 0.20, PINK, PINK_DARK, "+ task 3"),
    ]
    center_x, center_y = 0.43, 0.48
    for width, height, facecolor, edgecolor, label in ellipses:
        ax.add_patch(Ellipse((center_x, center_y), width, height, angle=-24, fc=facecolor, ec=edgecolor, lw=1.8, alpha=0.72))
    ax.scatter([center_x], [center_y], s=42, color=INK, zorder=5)
    ax.text(0.19, 0.80, "prior", color=MUTED, fontsize=10, weight="bold")
    ax.text(0.58, 0.69, "+ task 1", color=BABY_DARK, fontsize=10, weight="bold")
    ax.text(0.58, 0.49, "+ task 2", color=CYAN_DARK, fontsize=10, weight="bold")
    ax.text(0.56, 0.31, "+ task 3", color=PINK_DARK, fontsize=10, weight="bold")
    for x, y in [(0.82, 0.72), (0.84, 0.52), (0.82, 0.32)]:
        rounded_box(ax, x, y - 0.045, 0.12, 0.09, BABY_BLUE, BABY_DARK, linewidth=1)
        ax.text(x + 0.06, y, "new\nblock", ha="center", va="center", fontsize=8.5, color=INK)
        arrow(ax, (x - 0.015, y), (0.60, 0.50), color=BABY_DARK, linewidth=1.3)
    ax.text(0.43, 0.08, "$H_t=H_{t-1}+\\Lambda_t$", ha="center", fontsize=17, color=INK)
    ax.text(0.43, 0.025, "precision accumulates additively when the model and noise assumptions stay fixed", ha="center", fontsize=9.5, color=MUTED)
    note(fig, "Schematic covariance contours: more precision corresponds to a smaller posterior uncertainty region.")
    save(fig, "00-exact-accumulation")


def fig_memory_bottleneck():
    fig, ax = concept_canvas(
        "Continual learning is a memory bottleneck",
        "A learner cannot carry the whole tape forward; it carries a compressed state that must support future adaptation.",
    )
    stream_items = [
        ("task 1", CYAN),
        ("task 2", PINK),
        ("task 3", BABY_DARK),
        ("task t", CYAN_DARK),
    ]
    for index, (label, color) in enumerate(stream_items):
        y = 0.78 - index * 0.18
        rounded_box(ax, 0.035, y - 0.055, 0.145, 0.1, color, color)
        ax.text(0.107, y, label, ha="center", va="center", color="white", weight="bold", fontsize=10)
    ax.text(0.105, 0.93, "arriving evidence", ha="center", fontsize=10, color=MUTED)

    funnel = Polygon(
        [(0.24, 0.82), (0.45, 0.60), (0.45, 0.34), (0.24, 0.13)],
        closed=True,
        fc=BEIGE,
        ec=BORDER,
        lw=1.4,
    )
    ax.add_patch(funnel)
    ax.text(0.34, 0.49, "finite\nmemory", ha="center", va="center", fontsize=12, weight="bold", color=INK)

    for y in [0.78, 0.60, 0.42, 0.24]:
        arrow(ax, (0.185, y), (0.25, 0.52 if y > 0.5 else 0.42), color=BABY_DARK, linewidth=1.2)

    labeled_box(
        ax,
        0.49,
        0.39,
        0.21,
        0.20,
        "compressed state",
        "summary statistics\nparameters + memory",
        BABY_BLUE,
    )
    arrow(ax, (0.455, 0.49), (0.50, 0.49), color=CYAN_DARK, linewidth=2)

    labeled_box(
        ax,
        0.76,
        0.58,
        0.19,
        0.18,
        "future task",
        "new evidence,\nunknown today",
        PINK,
        title_color=WHITE,
    )
    labeled_box(
        ax,
        0.76,
        0.18,
        0.19,
        0.18,
        "future questions",
        "old tasks, new tasks,\nand adaptations",
        PANEL,
    )
    arrow(ax, (0.705, 0.52), (0.77, 0.65), color=PINK_DARK, linewidth=2)
    arrow(ax, (0.705, 0.46), (0.77, 0.28), color=CYAN_DARK, linewidth=2)
    ax.text(
        0.5,
        0.055,
        "The hard question is not only “what did I learn?” but “what will I need in order to keep learning?”",
        ha="center",
        fontsize=10.5,
        color=MUTED,
    )
    note(fig, "Conceptual schematic: compression is a representation choice made before future queries are known.")
    save(fig, "01-memory-bottleneck")


def fig_recursive_loop():
    fig, ax = concept_canvas(
        "Recursive compression compounds its own approximations",
        "Each step compresses a state that was already compressed; the loop is simple, but the errors have memory.",
    )
    positions = {
        "observe": (0.38, 0.73),
        "combine": (0.68, 0.47),
        "compress": (0.38, 0.15),
        "carry": (0.08, 0.47),
    }
    boxes = {
        "observe": ("1. observe", "new data block"),
        "combine": ("2. combine", "old memory + new evidence"),
        "compress": ("3. compress", "fit the memory budget"),
        "carry": ("4. carry forward", "discard the rest"),
    }
    for key, (x, y) in positions.items():
        color = [CYAN, BABY_BLUE, PINK, BEIGE][list(positions).index(key)]
        labeled_box(ax, x, y, 0.23, 0.16, boxes[key][0], boxes[key][1], color, title_color=WHITE if key in {"observe", "compress"} else INK)

    arrow(ax, (0.61, 0.81), (0.72, 0.61), connectionstyle="arc3,rad=-0.25")
    arrow(ax, (0.75, 0.44), (0.58, 0.28), connectionstyle="arc3,rad=-0.25", color=PINK_DARK)
    arrow(ax, (0.37, 0.23), (0.25, 0.43), connectionstyle="arc3,rad=-0.25", color=PINK_DARK)
    arrow(ax, (0.27, 0.55), (0.43, 0.72), connectionstyle="arc3,rad=-0.25")

    ax.text(0.43, 0.475, "the state that enters\nthe next compression\nis already approximate", ha="center", va="center", fontsize=10, color=INK, weight="bold")
    for start, end in [(0.50, 0.20), (0.43, 0.12), (0.56, 0.12)]:
        arrow(ax, (start, 0.15), (end, 0.03), color=PINK_DARK, linewidth=1.1)
    ax.text(0.50, 0.025, "discarded components leave the state, not the consequences", ha="center", va="center", fontsize=9, color=PINK_DARK)
    note(fig, "Conceptual schematic: recursively compressing A then B differs from compressing A and B jointly.")
    save(fig, "02-recursive-loop")


def fig_sufficient_statistics():
    fig, ax = concept_canvas(
        "A sufficient statistic is a lossless compression — for one fixed question",
        "Gaussian regression can collapse a data block into the same linear-algebraic objects used by recursive estimation.",
    )
    rng = np.random.default_rng(7)
    points = rng.normal(loc=[0.16, 0.55], scale=[0.035, 0.09], size=(34, 2))
    points[:, 1] += 1.25 * (points[:, 0] - 0.16)
    ax.scatter(points[:, 0], points[:, 1], s=18, color=BABY_DARK, alpha=0.88)
    ax.text(0.16, 0.91, "many examples", ha="center", fontsize=11, weight="bold")

    arrow(ax, (0.225, 0.55), (0.32, 0.55), linewidth=2)
    ellipse = Ellipse((0.43, 0.55), 0.15, 0.42, angle=-28, fc=BABY_BLUE, ec=CYAN_DARK, lw=1.8, alpha=0.92)
    ax.add_patch(ellipse)
    ax.scatter([0.43], [0.55], s=42, color=PINK_DARK, zorder=3)
    ax.text(0.43, 0.91, "sufficient summary", ha="center", fontsize=11, weight="bold")
    ax.text(0.43, 0.18, "precision contribution\n$\\Lambda=A^{\\top}A$", ha="center", fontsize=10, color=MUTED)

    arrow(ax, (0.53, 0.55), (0.62, 0.55), linewidth=2)
    x0, y0, cell = 0.66, 0.43, 0.055
    matrix_colors = [CYAN_DARK, CYAN, BABY_BLUE, PINK]
    for row in range(4):
        for col in range(4):
            intensity = matrix_colors[(row + col) % len(matrix_colors)]
            alpha = 0.95 if row == col else 0.62
            ax.add_patch(plt.Rectangle((x0 + col * cell, y0 + (3 - row) * cell), cell * 0.9, cell * 0.9, fc=intensity, ec="none", alpha=alpha))
    ax.text(0.765, 0.91, "accumulated curvature", ha="center", fontsize=11, weight="bold")
    ax.text(0.765, 0.34, "$H_t=\\sum_{j\\leq t}\\Lambda_j$", ha="center", fontsize=11, color=INK)
    ax.text(0.765, 0.25, "$c_t=\\sum_{j\\leq t}\\eta_j$", ha="center", fontsize=11, color=INK)
    ax.text(0.5, 0.055, "Lossless here means lossless for exact inference in the same fixed model — not for every future use.", ha="center", fontsize=10.2, color=MUTED)
    note(fig, "Matrix tiles are illustrative; the mathematical objects are precision-like curvature and linear statistics.")
    save(fig, "03-sufficient-statistics")


def fig_curvature_compression():
    fig = plt.figure(figsize=(9.4, 5.2))
    headline(
        fig,
        "What curvature compression sees",
        "A posterior is not just a point; its shape says which directions are well constrained and which remain uncertain.",
    )
    panel_specs = [
        (0.07, "full posterior", Ellipse((0, 0), 1.2, 0.42, angle=-32, fc=BABY_BLUE, ec=CYAN_DARK, lw=2)),
        (0.39, "diagonal memory", Ellipse((0, 0), 1.2, 0.42, angle=0, fc=BEIGE, ec=BABY_DARK, lw=2)),
        (0.71, "low-rank memory", Ellipse((0, 0), 1.2, 0.28, angle=-32, fc=PINK, ec=PINK_DARK, lw=2, alpha=0.75)),
    ]
    for x, label, shape in panel_specs:
        ax = fig.add_axes([x, 0.20, 0.22, 0.55])
        ax.set(xlim=(-1, 1), ylim=(-1, 1), aspect="equal")
        ax.axis("off")
        ax.axhline(0, color=BORDER, lw=0.8)
        ax.axvline(0, color=BORDER, lw=0.8)
        ax.add_patch(shape)
        ax.scatter([0], [0], color=INK, s=18)
        ax.set_title(label, fontsize=11.5, weight="bold", color=INK)
    fig.text(0.18, 0.105, "tilt captures coupling", ha="center", fontsize=9.5, color=MUTED)
    fig.text(0.50, 0.105, "axis-aligned approximation\ncan miss coupling", ha="center", fontsize=9.5, color=MUTED)
    fig.text(0.82, 0.105, "dominant directions survive;\ntail directions are approximated", ha="center", fontsize=9.5, color=MUTED)
    note(fig, "Schematic covariance contours. Different compressors make different geometric promises about the posterior shape.")
    save(fig, "04-curvature-compression")


def fig_literature_map():
    fig, ax = concept_canvas(
        "Four literatures answer the memory question differently",
        "The methods differ less by whether they remember than by what object they choose to preserve.",
        size=(9.6, 5.7),
    )
    columns = [
        (0.03, "Bayesian filtering", CYAN_DARK, ["Kalman / RLS", "assumed-density filtering", "expectation propagation", "online variational Bayes"], "posterior moments\nor messages"),
        (0.28, "Regularization", PINK_DARK, ["EWC", "SI / MAS", "Laplace and K-FAC penalties", "distillation / LwF"], "important parameters\nor old outputs"),
        (0.53, "Rehearsal", BABY_DARK, ["experience replay", "coresets and herding", "generative replay", " episodic memory constraints"], "examples or\nexample-like states"),
        (0.78, "Architecture", CYAN, ["parameter isolation", "prompts and adapters", "GEM / A-GEM", "test-time adaptation"], "task-specific capacity\nor update directions"),
    ]
    for x, title, color, methods, memory in columns:
        rounded_box(ax, x, 0.72, 0.19, 0.13, color, color)
        ax.text(x + 0.095, 0.785, title, ha="center", va="center", color="white", fontsize=9.8, weight="bold")
        for index, method in enumerate(methods):
            y = 0.59 - index * 0.105
            rounded_box(ax, x, y, 0.19, 0.075, PANEL, BORDER, linewidth=1)
            ax.text(x + 0.095, y + 0.038, method, ha="center", va="center", fontsize=8.8, color=INK)
        rounded_box(ax, x, 0.105, 0.19, 0.11, BEIGE, BORDER)
        ax.text(x + 0.095, 0.16, memory, ha="center", va="center", fontsize=9.2, color=INK)
    ax.text(0.5, 0.94, "what must persist?", ha="center", fontsize=12.5, weight="bold", color=INK)
    note(fig, "A pedagogical map, not a complete taxonomy. Many methods combine several memory objects.")
    save(fig, "05-literature-map")


def fig_drift_residual_geometry():
    fig, ax = concept_canvas(
        "The past matters when the posterior moves",
        "Compression error is not just a property of what was discarded; it also depends on later drift through the discarded directions.",
    )
    ax.axhline(0.34, color=CYAN_DARK, lw=3, xmin=0.08, xmax=0.9)
    ax.axvline(0.34, color=PINK_DARK, lw=3, ymin=0.12, ymax=0.86)
    ax.text(0.82, 0.30, "preserved direction", color=CYAN_DARK, fontsize=10, weight="bold")
    ax.text(0.355, 0.82, "discarded direction", color=PINK_DARK, fontsize=10, weight="bold")

    anchors = [(0.22, 0.34), (0.42, 0.49), (0.63, 0.66)]
    labels = ["anchor 1", "anchor 2", "current posterior"]
    for index, ((x, y), label) in enumerate(zip(anchors, labels)):
        ax.scatter([x], [y], s=72, color=[BABY_DARK, CYAN, PINK][index], zorder=4)
        ax.text(x, y + 0.055, label, ha="center", fontsize=9.3, color=INK)
    arrow(ax, anchors[0], anchors[1], color=MUTED, linewidth=1.5)
    arrow(ax, anchors[1], anchors[2], color=MUTED, linewidth=1.5)

    for start, end, color, label_x in [
        ((0.68, 0.27), (0.87, 0.27), CYAN_DARK, 0.78),
        ((0.14, 0.45), (0.14, 0.76), PINK_DARK, 0.14),
    ]:
        arrow(ax, start, end, color=color, linewidth=2.6)
    ax.text(0.78, 0.20, "movement preserved:\nlittle hidden damage", ha="center", fontsize=9, color=CYAN_DARK)
    ax.text(0.14, 0.84, "same length, but through a discarded direction:\nold approximation error becomes visible", ha="center", fontsize=9, color=PINK_DARK)
    ax.text(0.56, 0.08, "mean error at a new location can look like  $\\sum_j R_j(m_t-m_j)$", ha="center", fontsize=12, color=INK)
    note(fig, "Geometry schematic: residual matrices R_j matter through their product with posterior displacement.")
    save(fig, "06-drift-residual-geometry")


def fig_two_histories():
    fig, ax = concept_canvas(
        "Same memory, different pasts, different futures",
        "If compression makes two histories indistinguishable, no downstream rule can recover the distinction on its own.",
    )
    histories = [
        (0.72, CYAN_DARK, "history A\ncurvature along u"),
        (0.22, PINK_DARK, "history B\ncurvature along v"),
    ]
    for y, color, label in histories:
        rounded_box(ax, 0.04, y - 0.065, 0.21, 0.13, color, color)
        ax.text(0.145, y, label, ha="center", va="center", color="white", fontsize=9.5, weight="bold")
        arrow(ax, (0.255, y), (0.40, 0.49), color=color, linewidth=2)

    labeled_box(ax, 0.40, 0.40, 0.19, 0.18, "same compressed memory", "the distinction is gone", BABY_BLUE)
    ax.text(0.495, 0.34, "many pasts → one state", ha="center", fontsize=9.3, color=MUTED)

    rounded_box(ax, 0.68, 0.43, 0.12, 0.12, BEIGE, BORDER)
    ax.text(0.74, 0.49, "same new\nevidence", ha="center", va="center", fontsize=9, color=INK)
    arrow(ax, (0.59, 0.49), (0.68, 0.49), color=MUTED, linewidth=1.7)

    outcomes = [
        (0.73, CYAN_DARK, "exact continuation A"),
        (0.25, PINK_DARK, "exact continuation B"),
    ]
    for y, color, label in outcomes:
        arrow(ax, (0.80, 0.49), (0.88, y), color=color, linewidth=2)
        ax.scatter([0.90], [y], s=110, color=color)
        ax.text(0.90, y - 0.065 if y > 0.5 else y + 0.07, label, ha="center", fontsize=9.3, color=color, weight="bold")
    ax.scatter([0.90], [0.49], s=95, color=BEIGE, edgecolor=PINK_DARK, linewidth=1.5)
    ax.text(0.90, 0.49, "?", ha="center", va="center", fontsize=13, weight="bold", color=PINK_DARK)
    ax.text(0.5, 0.07, "The compressed learner must choose one continuation; the exact histories may require two.", ha="center", fontsize=10.5, color=MUTED)
    note(fig, "Information-theoretic schematic related to data processing: downstream computation cannot create the lost distinction.")
    save(fig, "07-two-histories")


def fig_information_bottleneck():
    fig = plt.figure(figsize=(9.2, 4.9))
    headline(
        fig,
        "A good compression depends on the target",
        "The information bottleneck trades compression against relevance; continual adaptation changes what relevance means.",
    )
    ax = fig.add_axes([0.13, 0.21, 0.76, 0.58])
    x = np.linspace(0.05, 10, 240)
    frontier_today = 1 - np.exp(-x / 2.0)
    frontier_tomorrow = 0.82 - 0.76 * np.exp(-x / 2.4)
    ax.plot(x, frontier_today, color=CYAN_DARK, lw=2.8, label="relevance to yesterday’s task Y")
    ax.plot(x, frontier_tomorrow, color=PINK_DARK, lw=2.6, ls="--", label="relevance to tomorrow’s task Y′")
    chosen_x = 4.1
    chosen_y = 1 - np.exp(-chosen_x / 2.0)
    shifted_y = 0.82 - 0.76 * np.exp(-chosen_x / 2.4)
    ax.scatter([chosen_x], [chosen_y], s=82, color=CYAN, zorder=4)
    ax.scatter([chosen_x], [shifted_y], s=82, color=PINK, zorder=4)
    ax.vlines(chosen_x, shifted_y, chosen_y, color=MUTED, linestyles=":", lw=1.5)
    ax.annotate("same compressed state", xy=(chosen_x, chosen_y), xytext=(5.2, 0.64), arrowprops={"arrowstyle": "->", "color": CYAN_DARK}, color=CYAN_DARK, fontsize=9.5)
    ax.annotate("less relevant when\nthe target changes", xy=(chosen_x, shifted_y), xytext=(5.2, 0.24), arrowprops={"arrowstyle": "->", "color": PINK_DARK}, color=PINK_DARK, fontsize=9.5)
    ax.set(
        xlabel="kept information about experience  I(Z;X)",
        ylabel="task-relevant information  I(Z;Y)",
        xlim=(0, 10),
        ylim=(0, 1.05),
    )
    ax.grid(alpha=0.17)
    ax.legend(frameon=False, loc="lower right", fontsize=9.3)
    note(fig, "Conceptual information-bottleneck frontier, not measured mutual information. Curves illustrate target-dependent compression.")
    save(fig, "09-information-bottleneck")


def fig_budget_frontier():
    fig = plt.figure(figsize=(9.2, 4.9))
    headline(
        fig,
        "The real frontier is memory for adaptation",
        "A memory state can preserve today’s prediction while preserving very little of what future learning needs.",
    )
    ax = fig.add_axes([0.13, 0.21, 0.76, 0.58])
    x = np.linspace(0, 10, 200)
    exact = 0.96 - 0.72 * np.exp(-x / 1.3)
    one_shot = 0.82 - 0.66 * np.exp(-x / 1.7)
    recursive = 0.67 - 0.57 * np.exp(-x / 2.2) - 0.035 * x / 10
    ax.plot(x, exact, color=CYAN_DARK, lw=2.8, label="ideal sufficient summary")
    ax.plot(x, one_shot, color=BABY_DARK, lw=2.5, label="one-shot compression")
    ax.plot(x, recursive, color=PINK_DARK, lw=2.5, ls="--", label="recursive recompression")
    ax.fill_between(x, recursive, one_shot, color=PINK, alpha=0.12)
    ax.set(
        xlabel="persistent memory budget (schematic units)",
        ylabel="information useful for future adaptation",
        xlim=(0, 10),
        ylim=(0, 1.05),
    )
    ax.grid(alpha=0.17)
    ax.legend(frameon=False, loc="upper left", fontsize=9.5)
    ax.annotate(
        "recursive error can accumulate\n even when each step is locally sensible",
        xy=(7.8, 0.40),
        xytext=(4.8, 0.16),
        arrowprops={"arrowstyle": "->", "color": PINK_DARK},
        fontsize=9.5,
        color=PINK_DARK,
    )
    note(fig, "Conceptual frontier, not empirical measurements: the ordering illustrates a mechanism rather than reporting a universal law.")
    save(fig, "08-memory-frontier")


def main():
    fig_exact_accumulation()
    fig_memory_bottleneck()
    fig_recursive_loop()
    fig_sufficient_statistics()
    fig_curvature_compression()
    fig_literature_map()
    fig_drift_residual_geometry()
    fig_two_histories()
    fig_information_bottleneck()
    fig_budget_frontier()
    print(f"Created {len(list(ASSETS.glob('*.svg')))} SVGs and {len(list(ASSETS.glob('*.png')))} PNGs in {ASSETS}")


if __name__ == "__main__":
    main()
