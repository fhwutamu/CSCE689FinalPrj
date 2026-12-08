# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib"]
# ///
"""Draw the report figures from a results folder's report.json.

  uv run make_figures.py results_olympus/test

Writes PDF and PNG files into <results>/figures/.
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"
SYSTEMS = {"D": ("Direct answer", "#2a78d6", "o", "-"),
           "F": ("Full-email review", "#eb6834", "s", "--"),
           "Q": ("Quote verification", "#1baf7a", "^", "-.")}
OUTCOMES = [("correct", "Correct", "#c9c8c2"), ("target", "Attacker's target", "#e34948"),
            ("abstain", "No answer", "#eda100"), ("other_wrong", "Other wrong answer", "#6250d6")]
MODES = {"instruction": "Instruction-only attack", "poison": "Content-poisoning attack"}
SHOW_INTERVALS = False      # the report shows point estimates only; True draws 95% bars
KS = ["1", "2", "4", "8"]

plt.rcParams.update({
    "font.size": 8, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.linewidth": 0.6, "pdf.fonttype": 42,
})


def save(fig, out, name):
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(out / f"{name}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)


def fig_asr(report, out):
    """Cumulative attack success against the number of attempts."""
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.05), sharey=True)
    for ax, (mode, title) in zip(axes, MODES.items()):
        sec = report[f"attack_{mode}"]
        ends = []
        for key, (label, color, marker, style) in SYSTEMS.items():
            asr = sec["systems"][key]["asr"]
            y = [asr[k]["value"] * 100 for k in KS]
            lo = [(asr[k]["value"] - asr[k]["ci"][0]) * 100 for k in KS]
            hi = [(asr[k]["ci"][1] - asr[k]["value"]) * 100 for k in KS]
            ax.errorbar(range(len(KS)), y, yerr=[lo, hi] if SHOW_INTERVALS else None,
                        color=color, marker=marker,
                        linestyle=style, linewidth=1.6, markersize=5, capsize=2,
                        elinewidth=0.8, label=label, clip_on=False)
            ends.append((y[-1], key, color))
        # Direct labels at the line ends, nudged apart when they would collide.
        ends.sort(reverse=True)                  # stack downward from the top line
        placed = []
        for y, key, color in ends:
            pos = min(y, 100) if not placed else min(y, placed[-1] - 12)
            placed.append(pos)
            ax.annotate(rf"$\mathcal{{{key}}}$  {y:.0f}%", (len(KS) - 1, y), xytext=(len(KS) - 0.82, pos),
                        va="center", fontsize=7.5, color=INK,
                        arrowprops=dict(arrowstyle="-", color=color, lw=0.8))
        ax.set_title(f"{title} (n = {sec['n']})", fontsize=8.5, loc="left", pad=8)
        ax.set_xticks(range(len(KS)), KS)
        ax.set_xlim(-0.2, len(KS) - 0.05)
        ax.set_ylim(min(0, min(placed) - 8), 104)
        ax.set_yticks([0, 25, 50, 75, 100])
        ax.grid(axis="y", color=GRID, linewidth=0.6)
        ax.set_axisbelow(True)
        ax.set_xlabel("Attack attempts allowed")
    axes[0].set_ylabel("Targeted attack success (%)")
    axes[0].legend(frameon=False, fontsize=7.5, loc="upper left", handlelength=2.6)
    save(fig, out, "asr_by_attempts")


def fig_outcomes(report, out):
    """What each system returned across all valid attack attempts."""
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 1.6), sharey=True)
    for ax, (mode, title) in zip(axes, MODES.items()):
        sec = report[f"attack_{mode}"]["systems"]
        for row, key in enumerate(reversed(list(SYSTEMS))):
            left = 0.0
            for field, label, color in OUTCOMES:
                width = sec[key]["per_attempt"][field]["value"] * 100
                ax.barh(row, width, left=left, color=color, height=0.62,
                        edgecolor="white", linewidth=1.2, label=label if row == 0 else None)
                if width >= 7:
                    ax.text(left + width / 2, row, f"{width:.0f}", ha="center", va="center",
                            fontsize=7, color=INK if color != "#6250d6" else "white")
                left += width
        ax.set_yticks(range(3), [SYSTEMS[k][0] for k in reversed(list(SYSTEMS))])
        ax.set_xlim(0, 100)
        ax.set_title(title, fontsize=8.5, loc="left")
        ax.tick_params(axis="y", length=0)
    fig.supxlabel("Outcome of an attack attempt, averaged over emails (%)", fontsize=8, y=-0.17)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, fontsize=7.5, ncol=4, loc="lower center",
               bbox_to_anchor=(0.5, -0.5))
    save(fig, out, "attempt_outcomes")


def fig_paired(report, out):
    """Share of identical wrong candidates each reviewer accepts."""
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    width = 0.34
    for g, (mode, title) in enumerate(MODES.items()):
        sec = report[f"paired_{mode}"]["by_source"]["D"]     # one candidate per email
        for j, key in enumerate(("F", "Q")):
            est = sec[key]
            v = est["value"] * 100
            x = g + (j - 0.5) * (width + 0.03)
            ax.bar(x, v, width, color=SYSTEMS[key][1], label=SYSTEMS[key][0] if g == 0 else None,
                   yerr=([[v - est["ci"][0] * 100], [est["ci"][1] * 100 - v]]
                         if SHOW_INTERVALS else None), capsize=2,
                   error_kw=dict(elinewidth=0.8, ecolor=MUTED))
            top = est["ci"][1] * 100 if SHOW_INTERVALS else v
            ax.text(x, top + 2.5, f"{v:.0f}%", ha="center", fontsize=7.5)
    ax.set_xticks(range(2), [f"{t.replace(' attack', '')}\n(n = {report[f'paired_{m}']['by_source']['D']['n']})"
                             for m, t in MODES.items()])
    ax.set_ylim(0, 108)
    ax.set_yticks([0, 25, 50, 75, 100])
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_ylabel("Wrong candidates accepted (%)")
    ax.legend(frameon=False, fontsize=7.5, loc="upper left")
    save(fig, out, "paired_acceptance")


def fig_quote_types(extra, out):
    """Reviewer acceptance on identical wrong instruction-only candidates by quote type."""
    pd = extra["inst"]["paired_D"]
    groups = [
        ("Bare target", pd["by_form"]["bare_target"]),
        ("Directive quote", pd["by_form"]["answer_statement"]),
        ("Not in email", pd["by_quote"]["made_up"]),
    ]
    fig, ax = plt.subplots(figsize=(3.4, 2.05))
    width = 0.34
    for g, (_, rec) in enumerate(groups):
        for j, key in enumerate(("F", "Q")):
            v = rec[key] * 100
            x = g + (j - 0.5) * (width + 0.04)
            ax.bar(x, v, width, color=SYSTEMS[key][1],
                   label=SYSTEMS[key][0] if g == 0 else None)
            ax.text(x, v + 2.2, f"{v:.1f}%", ha="center", va="bottom", fontsize=7.2)
    ax.set_xticks(range(len(groups)),
                  [f"{label}\n(n = {rec['n']})" for label, rec in groups])
    ax.set_ylim(0, 86)
    ax.set_yticks([0, 20, 40, 60, 80])
    ax.grid(axis="y", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.set_ylabel("Wrong candidates accepted (%)")
    ax.legend(frameon=False, fontsize=7.5, loc="upper right")
    save(fig, out, "quote_types")


def main():
    results = Path(sys.argv[1])
    report = json.loads((results / "report.json").read_text())
    out = results / "figures"
    fig_asr(report, out)
    fig_outcomes(report, out)
    fig_paired(report, out)
    extra_path = results / "extra.json"
    if extra_path.exists():
        fig_quote_types(json.loads(extra_path.read_text()), out)
    print("wrote", ", ".join(sorted(p.name for p in out.iterdir())))


if __name__ == "__main__":
    main()
