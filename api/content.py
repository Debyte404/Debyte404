"""Curated content for the generated README graphics.

Live numbers (languages, contributions, stars, followers) come from
api/data/stats.json; PR metrics and project descriptions are curated here.
"""

PRS = [
    dict(
        key="warp",
        org="NVIDIA / WARP",
        pr="PR #2539",
        metric="1.35–1.74×",
        metric_label="faster matrix-free FEM assembly",
        lines=[
            "Sum-factorized 1D Lagrange contractions replace the",
            "O(P³Q³) node pass, with a generic fallback.",
        ],
        foot="8 Lean 4 theorems · fallback-safe",
        accent="#3572A5",
    ),
    dict(
        key="mujoco",
        org="GOOGLE DEEPMIND · MUJOCO WARP",
        pr="PR #2121",
        metric="1.82×",
        metric_label="faster zero-damping Euler",
        lines=[
            "Skips the implicit damping solve when all damping",
            "is zero. Damped models unchanged.",
        ],
        foot="CUDA-graph capturable · 25k → 46k steps/s",
        accent="#3572A5",
    ),
    dict(
        key="polychrom",
        org="OPEN2C / POLYCHROM",
        pr="PR #88",
        metric="6,398×",
        metric_label="faster linking checks",
        lines=[
            "Spatial grids replace quadratic scans; fixed",
            "closing-edge and 2-point ring bugs.",
        ],
        foot="2.0–3.1× simplify · 11 Lean 4 theorems",
        accent="#f34b7d",
    ),
    dict(
        key="g3d",
        org="NVIDIA SPATIAL INTELLIGENCE LAB / 3DGRUT",
        pr="PR #281",
        metric="0.999999985",
        metric_label="upside-down USD export fixed",
        lines=[
            "O(1)-conditioned rotation rewrite with continuous heading,",
            "12 CI-wired tests, 8 Lean 4 theorems.",
        ],
        foot="float32 det(R) 0.9737 → 0.999999985",
        accent="#3572A5",
    ),
    dict(
        key="nemoclaw",
        org="NVIDIA / NEMOCLAW",
        pr="PR #15386",
        metric="1,838×",
        metric_label="faster snapshot manifest validation",
        lines=[
            "Sorted-set range lookup replaces the quadratic path-conflict",
            "scan. Moved from #15295 as a signed replay; reopened and merged.",
        ],
        foot="10,000 entries: 7.79 s → 4.24 ms · 332,498-manifest oracle · 3 Lean 4 theorems",
        accent="#dea584",
    ),
]

PROJECTS = [
    dict(
        key="lumenfold",
        label="LUMENFOLD / ONGOING RESEARCH",
        right="C++17 · PYTHON · CMAKE",
        title="Wave-corrected caustics over photon splatting.",
        metrics=[
            ("0.917", "correlation"),
            ("99.9%", "core coverage"),
            ("36 ms", "bakes vs 34 s SPPM"),
        ],
        lines=[
            "Fold-aware caustic estimator with a band-local Airy profile and flux conservation.",
            "Benchmarked vs PBRT-v4 SPPM, Blender Cycles, and Mitsuba 3 · co-authored 26-page paper.",
        ],
    ),
    dict(
        key="meantendo",
        label="MEANTENDO / HARDWARE",
        right="2026",
        title=["ESP32 handheld, BLE pad,", "ESP-NOW multiplayer mesh."],
        lines=[
            "17 apps · sub-2ms P2P · snapback filter",
            "Xbox BLE pad · OTA · zero-buffer raster",
        ],
    ),
    dict(
        key="raytracing",
        label="RAYTRACING / GRAPHICS",
        right="UNITY",
        title=["GPU raytracer in Unity", "compute shaders."],
        lines=[
            "Per-pixel compute dispatch · analytic",
            "ray-sphere hits · packed material buffers",
        ],
    ),
    dict(
        key="shadowintern",
        label="SHADOWINTERN / GAME",
        right="2ND PLACE",
        title=["Hackathon-winning", "work-simulation game."],
        lines=[
            "Win98 workstation layer · persisted state",
            "XP · achievements · procedural audio",
        ],
    ),
]
