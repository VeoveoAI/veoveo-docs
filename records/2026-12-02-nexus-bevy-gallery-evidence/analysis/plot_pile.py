"""Render the predeclared pile-repeatability sample. Run with matplotlib 3.10."""
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

evidence = Path(__file__).resolve().parent.parent
upstream = evidence / "upstream-runs" / "box-pile"
variation = evidence / "pile-variation"
upstream_repeats = [upstream / f"repeat-{i:02d}" / "summary.json" for i in range(3, 15)]
bevy_repeats = sorted((variation / "bevy").glob("*/summary.json"))
assert len(upstream_repeats) == 12 and len(bevy_repeats) == 6


def bounds(path, tick):
    record = json.loads(path.read_text())
    if "records" in record:
        return next(r["body_origin_bounds"] for r in record["records"] if r["tick"] == tick)
    run = record.get("report") or record["status"]
    return next(c["observation"]["body_origin_bounds"] for c in run["checkpoints"] if c["tick"] == tick)


chrome = evidence / "full-chrome" / "box-pile" / "summary.json"
axes_info = [(0, 0, "Minimum X"), (0, 1, "Minimum Y"), (1, 0, "Maximum X"), (1, 1, "Maximum Y")]
fig, panels = plt.subplots(2, 4, figsize=(10.5, 4.8), layout="constrained")
fig.suptitle("Horizontal bounds of the 4,000-box pile", fontsize=16, weight="bold")
colors = ["#244b67", "#c06020", "#077958"]
for row, tick in enumerate((240, 600)):
    for col, (bound, axis, label) in enumerate(axes_info):
        panel = panels[row, col]
        for y, (items, color) in enumerate(zip((upstream_repeats, bevy_repeats, [chrome]), colors, strict=True)):
            values = [bounds(path, tick)[bound][axis] for path in items]
            panel.hlines(y, min(values), max(values), color=color, alpha=0.55, linewidth=1)
            # Vertical offsets separate overlapping samples and encode no physical quantity.
            offsets = [y + (((n * 5) % 7) - 3)*0.025 for n in range(len(values))]
            panel.scatter(values, offsets, c=color, s=22, alpha=0.8, edgecolors="none", zorder=2)
        if row == 0:
            panel.set_title(label, fontsize=11)
        if col == 0:
            panel.set_ylabel(f"Tick {tick}", weight="bold")
        panel.set(yticks=[], ylim=(2.45, -0.55), xlabel="Position (m)" if row == 1 else "")
        panel.grid(axis="x", alpha=0.2)
        panel.spines[["left","right","top"]].set_visible(False)
handles = [Line2D([], [], linestyle="", marker="o", color=c, label=l) for c, l in zip(colors, (
    "Upstream · 12 fresh runs", "Bevy native · 6 fresh runs", "Bevy Chrome · 1 run"), strict=True)]
fig.legend(handles=handles, loc="outside lower center", ncol=3, frameon=False)
fig.savefig(variation / "horizontal-bounds.png", dpi=160, facecolor="white")
