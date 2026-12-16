<p align="center"><a href="https://debyte.space"><img src="api/hero.svg" width="100%" alt="Ankit Chetri - cat-coded builder turning ideas into working systems; open to research apprenticeships and internships"></a></p>

<p align="center">
<a href="https://debyte.space"><b>Website</b></a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/ankit-chetri-debyte-910b46300/"><b>LinkedIn</b></a> &nbsp;·&nbsp; <a href="https://orcid.org/0009-0004-2672-3503"><b>ORCID</b></a> &nbsp;·&nbsp; <a href="https://drive.google.com/file/d/1oZzJXBH-rjmzZ3gGgn4evf0JkhwsEEQ1/view"><b>Résumé</b></a> &nbsp;·&nbsp; <a href="mailto:ankit.byte.404@gmail.com">ankit.byte.404@gmail.com</a> &nbsp;·&nbsp; Jaipur, India
</p>

## Upstream

<p align="center"><img src="api/oss.svg" width="100%" alt="Five merged open-source pull requests: NVIDIA Warp #2539, MuJoCo Warp #2121, polychrom #88, 3DGRUT #281, and NemoClaw #15386"></p>

<p align="center"><sub><a href="https://github.com/NVIDIA/warp/pull/2539">warp #2539</a> &nbsp;·&nbsp; <a href="https://github.com/google-deepmind/mujoco_warp/pull/2121">mujoco_warp #2121</a> &nbsp;·&nbsp; <a href="https://github.com/open2c/polychrom/pull/88">polychrom #88</a> &nbsp;·&nbsp; <a href="https://github.com/nv-tlabs/3dgrut/pull/281">3dgrut #281</a> &nbsp;·&nbsp; <a href="https://github.com/NVIDIA/NemoClaw/pull/15386">nemoclaw #15386</a></sub></p>

<details>
<summary><b>PR notes, with links</b></summary>

| Merged | Change | PR |
| --- | --- | --- |
| **[NVIDIA Warp](https://github.com/NVIDIA/warp)** · Python, CUDA | **1.35–1.74× faster matrix-free FEM assembly.** Sum-factorized 1D Lagrange contractions replace the generic O(P³Q³) node pass on tensor-product cells, with eligibility checks and generic fallback. 8 Lean 4 theorems. | [#2539](https://github.com/NVIDIA/warp/pull/2539) |
| **[MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp)** · Python, NVIDIA Warp | **1.82× faster zero-damping Euler steps.** Device-side damping check and CUDA-graph-capturable branch skip the implicit solve when all damping is zero; 25,329 → 46,086 steps/s on a 200-link chain, damped models unchanged. | [#2121](https://github.com/google-deepmind/mujoco_warp/pull/2121) |
| **[polychrom](https://github.com/open2c/polychrom)** · C++, Python | **2.0–3.1× faster topology simplification.** Fixed knot-changing closing-edge and 2-point ring bugs; conservative spatial grids replace quadratic scans; up to 6,398× faster linking checks. 11 Lean 4 theorems. | [#88](https://github.com/open2c/polychrom/pull/88) |
| **[3DGRUT](https://github.com/nv-tlabs/3dgrut)** · NVIDIA Spatial Intelligence Lab · Python, NumPy | **Upside-down USD export fixed.** O(1)-conditioned normalization rewrite (float32 det(R): 0.9737 → 0.999999985), continuous heading, 12 CI-wired tests. 8 Lean 4 theorems. | [#281](https://github.com/nv-tlabs/3dgrut/pull/281) |
| **[NemoClaw](https://github.com/NVIDIA/NemoClaw)** · NVIDIA · Rust | **1,415–1,838× faster snapshot manifest validation**, up to 6,058× at 40,000 entries. One sorted-set range lookup per name replaces the quadratic path-conflict scan (10,000 entries: 7.79 s → 4.24 ms on Windows, 4.42 s → 3.12 ms on WSL2); 4,095-manifest exhaustive test, 332,498-manifest exact-error oracle, 3 Lean 4 theorems. Moved from [#15295](https://github.com/NVIDIA/NemoClaw/pull/15295) as a signed replay; reopened after auto-close. | [#15386](https://github.com/NVIDIA/NemoClaw/pull/15386) |

</details>

## Selected work

<p align="center"><img src="api/work.svg" width="100%" alt="Selected work: LUMENFOLD wave-corrected caustics, Meantendo ESP32 handheld, Unity raytracing lab, and ShadowIntern game"></p>

<p align="center"><sub><a href="https://github.com/Debyte404/LUMENFOLD">LUMENFOLD</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/Meantendo">Meantendo</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/Raytracing">Raytracing</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/randomize-hackthon">ShadowIntern</a></sub></p>

<details>
<summary><b>Project notes, with links</b></summary>

- **[LUMENFOLD](https://github.com/Debyte404/LUMENFOLD)** · C++17, Python, CMake. Ongoing research: wave-corrected caustics over photon splatting. A fold-aware caustic estimator with a band-local Airy profile and flux-conserving redistribution, benchmarked against PBRT-v4 SPPM, Blender Cycles, and Mitsuba 3. 0.917 correlation vs an independent 810k-ray trace (0.853 SPPM, 0.828 Cycles), 99.9% caustic-core coverage, 36 ms bakes vs 34 s SPPM on one scene, and a co-authored 26-page paper.
- **[Meantendo](https://github.com/Debyte404/Meantendo)** · ESP32, C++, PlatformIO, ESP-NOW, BLE. Low-cost handheld console, BLE controller, and low-latency wireless arcade system: 17 apps/games, sub-2ms ESP-NOW P2P multiplayer, kinematic snapback filtering, Xbox BLE gamepad, GitHub OTA updates, and a zero-buffer line raster engine.
- **[Raytracing](https://github.com/Debyte404/Raytracing)** · Unity, C#, HLSL. GPU raytracer that dispatches compute threads per pixel, builds world-space camera rays, resolves analytic ray-sphere intersections, and streams packed material data through ComputeBuffers.
- **[ShadowIntern](https://github.com/Debyte404/randomize-hackthon)** · React, Three.js, Zustand, TailwindCSS. Hackathon-winning work-simulation game with a Windows 98-style workstation layer, persisted state, burnout, XP/levels, achievements, procedural audio, and a bounded tick loop.

</details>

## Experience

**NovelPedia · KarmicSphere Media Pvt. Ltd.** — Jaipur, India · May 2026 – Aug 2026  
*Founding Frontend Lead Engineer*
- Shipped 21+ merged PRs across a production Next.js, React, Django, and PostgreSQL monorepo spanning reader, author-dashboard, and admin-panel applications.
- Delivered homepage/banner systems, glossary/gallery workflows, badge/profile visuals, loading UX, and deployment fixes; debugged upload, scroll, and layout regressions.

**NovelPedia · KarmicSphere Media Pvt. Ltd.** — Jaipur, India · Jul 2025 – Oct 2025  
*Junior Software Developer (Intern)*
- Built responsive author-dashboard interfaces with Next.js, TailwindCSS, and Django REST APIs; traced frontend/backend issues and validated fixes across app surfaces.

**Paint Your Story** — Remote · Mar 2025 – Jun 2025  
*Software Development Intern*
- Developed MongoDB-backed MERN and Flask modules for authentication, payment, and email workflows with third-party API integrations.

## Range

<p align="center"><img src="api/range.svg" width="100%" alt="Language distribution by bytes across public source repositories, live from the GitHub API"></p>

- **Systems** — C, C++, Rust, CUDA, Lean 4, compilers, GPU kernels, Linux, embedded, profiling
- **Graphics** — Compute shaders, raytracing, wave-corrected caustics, Blender, Unity
- **Product** — TypeScript, React, Next.js, Django, PostgreSQL, TailwindCSS, Node.js
- **Hardware** — ESP32, ESP-NOW, BLE, OTA, ST7735, PlatformIO, Arduino

## Pulse

<p align="center"><img src="api/pulse.svg" width="100%" alt="GitHub pulse: contributions, followers, stars, and source repositories refreshing daily"></p>

## Recognition

- **2nd Place**, The Fest 3.0 Hackathon (RANDOMIZE MUJ), 2026 — for ShadowIntern
- **Certificate of Recognition**, CodeTantra, Oct 2026 — ESP32 security research and responsible disclosure (CT-SR-2026-010)

---

<p align="center">
<a href="mailto:ankit.byte.404@gmail.com"><b>Email</b></a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/ankit-chetri-debyte-910b46300/"><b>LinkedIn</b></a> &nbsp;·&nbsp; <a href="https://debyte.space"><b>debyte.space</b></a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://orcid.org/0009-0004-2672-3503"><b>ORCID</b></a> &nbsp;·&nbsp; <a href="https://drive.google.com/file/d/1oZzJXBH-rjmzZ3gGgn4evf0JkhwsEEQ1/view"><b>Résumé</b></a>
</p>

<p align="center"><b>Open to</b> research apprenticeships and internships.</p>

<p align="center"><sub>Graphics generated by <a href="api/build.py"><code>api/build.py</code></a> from the GitHub API · data in <a href="api/data/stats.json"><code>api/data/stats.json</code></a> · refreshed by <a href=".github/workflows/refresh-graphics.yml">a scheduled Action</a>.</sub></p>

<p align="center"><sub>Cat-coded in Jaipur, built with curiosity and a suspicious number of cat tabs open.</sub></p>
