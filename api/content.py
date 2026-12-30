"""Curated content for the generated README graphics.

Live numbers (merged PR count, production PR count) come from
api/data/stats.json; PR metrics and project highlights are curated here.
"""

PRS = [
    dict(
        key="warp",
        org="NVIDIA · WARP",
        pr="PR #2539",
        metric="1.35–1.74×",
        metric_label="faster matrix-free FEM assembly",
        note="8 Lean 4 proofs",
    ),
    dict(
        key="g3d",
        org="NVIDIA SPATIAL INTELLIGENCE LAB · 3DGRUT",
        pr="PR #281",
        metric="−Y → +Y",
        metric_label="upside-down USD export fixed",
        note="8 Lean 4 proofs · 12 tests",
    ),
    dict(
        key="nemoclaw",
        org="NVIDIA · NEMOCLAW",
        pr="PR #15386",
        metric="1,415–1,838×",
        metric_label="faster snapshot manifest validation",
        note="up to 6,058× at 40k entries",
    ),
    dict(
        key="mujoco",
        org="GOOGLE DEEPMIND · MUJOCO WARP",
        pr="PR #2121",
        metric="1.82×",
        metric_label="faster zero-damping Euler steps",
        note="25k → 46k steps/s",
    ),
    dict(
        key="polychrom",
        org="OPEN2C · POLYCHROM",
        pr="PR #88",
        metric="2.0–3.1×",
        metric_label="faster topology simplification",
        note="up to 6,398× linking checks",
    ),
]

PROJECTS = [
    dict(
        key="shomei",
        label="SHOMEI · 3D POINT CLOUD REGISTRATION",
        stack="C11 · PYTHON · NUMPY · PYTORCH · LEAN 4",
        title="Low-overlap 3D registration on a 2.9 ms budget.",
        metrics=[
            ("40.78% → 51.54%", "pose success within 2.9 ms"),
            ("2.36 → 1.09 ms", "median CPU verification"),
        ],
        note="1,256 3DLoMatch pairs · 299 ETH3D pairs · 25 Lean 4 theorems · preprint draft",
        chart=[
            ("Mutual RANSAC", 40.78, False),
            ("Geometric filter", 49.06, False),
            ("Three finalists", 49.51, False),
            ("Split shortlist", 51.54, True),
        ],
    ),
    dict(
        key="lumenfold",
        label="LUMENFOLD · CAUSTICS",
        right="FIRST AUTHOR · 2026",
        title=["Wave-corrected caustics", "over photon splatting."],
        metrics=[
            ("0.917", "correlation vs 810k-ray trace"),
            ("36 ms", "bake vs 34 s SPPM (one scene)"),
        ],
        note="Benchmarked vs Cycles and PBRT-v4 SPPM · 26-page preprint.",
    ),
    dict(
        key="meantendo",
        label="MEANTENDO · ESP32",
        right="2026",
        title=["Handheld console with", "sub-2 ms wireless multiplayer."],
        metrics=[
            ("<2 ms", "ESP-NOW P2P multiplayer"),
            ("17", "apps & games"),
        ],
        note="ESP32 · BLE gamepad · OTA · zero-buffer line raster.",
    ),
]
