#!/usr/bin/env python3
"""Render Elsevier Graphical Abstract (1328x531 equivalent aspect, 300 DPI PNG + PDF)."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "figures"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})


def main():
    fig, ax = plt.subplots(figsize=(12.5, 4.8))
    ax.set_xlim(0, 125)
    ax.set_ylim(0, 48)
    ax.axis("off")

    # Banner Title
    ax.text(
        62.5, 45.8,
        "AI-Assisted Engineering Artifacts for Pitch-Based Porous Carbon Performance Optimization",
        ha="center", va="top", fontsize=12.0, fontweight="bold", color="#1B365D",
    )

    panels = [
        {
            "x": 2.0, "w": 27.5, "bg": "#EFF6FF", "edge": "#1B365D",
            "step": "1 · EPISTEMIC SUBSTRATE (L1)",
            "title": "Provenance-Bound Dossier",
            "bullets": [
                "• 303 heterogeneous pilot pages",
                "• 219 visually verified claims",
                "• Bbox + SHA-256 provenance",
                "• 100% Recall@10 (64 queries)",
                "• 0 sensitive-layer leaks",
            ],
            "footer": "Eliminates ungrounded RAG",
        },
        {
            "x": 33.0, "w": 28.0, "bg": "#F0FDFA", "edge": "#008080",
            "step": "2 · CONFLICT & PHYSICS AUDIT (L2)",
            "title": "Non-Silent Reconciliation",
            "bullets": [
                "• 5 pre-commissioning conflicts",
                "• 2x screw RPM & +34.5% feed",
                "• +2.4 wt% crosslinker gap ->",
                "  +27.0% kinetic shift (order 3.10)",
                "• 2.14x Da span -> 7.88% chi CV",
            ],
            "footer": "Yield recovery: 78.5% -> 99.5%",
        },
        {
            "x": 64.5, "w": 28.0, "bg": "#FFFBEB", "edge": "#D97706",
            "step": "3 · PHYSICS-CONSTRAINED BO (L3)",
            "title": "Pareto Scaffold Design",
            "bullets": [
                "• Soft/hard-carbon hybrid chi",
                "• Ryshkewitch V_p vs. >200 MPa",
                "• V_p 0.9-1.2 cm3/g, d_p <1.9 nm",
                "• 65.0% target-box hit rate",
                "• 3.94x over unreconciled DoE",
            ],
            "footer": "+20.4% vs. black-box GP-BO",
        },
        {
            "x": 96.0, "w": 27.0, "bg": "#FEF2F2", "edge": "#C0392B",
            "step": "4 · BOUNDED PILOT LOOP (L4)",
            "title": "Human-Gated Stability",
            "bullets": [
                "• Feedforward RTD compensator",
                "• V_p CV 1.10% / strength 1.39%",
                "• Well inside <=5% pilot ceiling",
                "• Hard PLC thermal/torque limits",
                "• Mandatory engineer sign-off",
            ],
            "footer": "Bounded epistemic & safety zone",
        },
    ]

    for i, p in enumerate(panels):
        card = patches.FancyBboxPatch(
            (p["x"], 4.0), p["w"], 36.5,
            boxstyle="round,pad=0.35,rounding_size=1.4",
            linewidth=1.6, edgecolor=p["edge"], facecolor=p["bg"],
        )
        ax.add_patch(card)

        # Header pill
        hdr = patches.FancyBboxPatch(
            (p["x"] + 1.0, 35.8), p["w"] - 2.0, 3.6,
            boxstyle="round,pad=0.15,rounding_size=0.8",
            linewidth=0, facecolor=p["edge"],
        )
        ax.add_patch(hdr)
        ax.text(p["x"] + p["w"] / 2, 37.6, p["step"], ha="center", va="center",
                fontsize=6.8, fontweight="bold", color="white")

        ax.text(p["x"] + p["w"] / 2, 32.6, p["title"], ha="center", va="center",
                fontsize=9.2, fontweight="bold", color="#0F172A")

        y_cur = 28.2
        for line in p["bullets"]:
            ax.text(p["x"] + 1.4, y_cur, line, ha="left", va="center",
                    fontsize=7.6, color="#1E293B")
            y_cur -= 3.7

        # Footer pill
        ftr = patches.FancyBboxPatch(
            (p["x"] + 1.0, 5.2), p["w"] - 2.0, 3.6,
            boxstyle="round,pad=0.15,rounding_size=0.8",
            linewidth=1.0, edgecolor=p["edge"], facecolor="white",
        )
        ax.add_patch(ftr)
        ax.text(p["x"] + p["w"] / 2, 7.0, p["footer"], ha="center", va="center",
                fontsize=6.9, fontweight="bold", color=p["edge"])

        if i < len(panels) - 1:
            ax.annotate(
                "", xy=(panels[i + 1]["x"] - 0.4, 22.5), xytext=(p["x"] + p["w"] + 0.4, 22.5),
                arrowprops=dict(arrowstyle="-|>", color="#475569", lw=2.0),
            )

    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"graphical_abstract.{ext}")
    plt.close(fig)
    print("Generated graphical_abstract.{png,pdf}")


if __name__ == "__main__":
    main()
