<h1 align="center">Ankit Chetri</h1>

<p align="center"><b>Cat-coded builder turning ideas into working systems: open-source kernels, GPU graphics, and ESP32 hardware.</b></p>

<p align="center">
<a href="https://debyte.space"><b>Website</b></a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/ankit-chetri-debyte-910b46300/"><b>LinkedIn</b></a> &nbsp;·&nbsp; <a href="https://orcid.org/0009-0004-2672-3503"><b>ORCID</b></a> &nbsp;·&nbsp; <a href="mailto:ankit.byte.404@gmail.com">ankit.byte.404@gmail.com</a> &nbsp;·&nbsp; Jaipur, India
</p>

<p align="center"><sub>Open to research apprenticeships and internships</sub></p>

I make systems faster, smaller, and more correct - from matrix-free physics solvers and wave-corrected caustics to ESP32 handhelds.

<p align="center"><a href="https://github.com/pulls?q=is%3Apr+author%3ADebyte404+is%3Amerged+sort%3Aupdated-desc"><img src="commits.svg" alt="Four open-source contributions merged in December 2026: NVIDIA Warp, MuJoCo Warp, polychrom, and 3DGRUT"></a></p>

<p align="center"><sub><a href="https://github.com/NVIDIA/warp/pull/2539">warp #2539</a> &nbsp;·&nbsp; <a href="https://github.com/google-deepmind/mujoco_warp/pull/2121">mujoco_warp #2121</a> &nbsp;·&nbsp; <a href="https://github.com/open2c/polychrom/pull/88">polychrom #88</a> &nbsp;·&nbsp; <a href="https://github.com/nv-tlabs/3dgrut/pull/281">3dgrut #281</a></sub></p>

<details>
<summary><b>The four, with links</b></summary>

| Merged | Change | PR |
| --- | --- | --- |
| **[NVIDIA Warp](https://github.com/NVIDIA/warp)** · Python, CUDA | **1.35-1.74x faster matrix-free FEM assembly.** Replaced the generic O(P³Q³) node pass with sum-factorized 1D Lagrange contractions on tensor-product cells, with eligibility checks and generic fallback. 8 Lean 4 theorems. | [#2539](https://github.com/NVIDIA/warp/pull/2539) |
| **[MuJoCo Warp](https://github.com/google-deepmind/mujoco_warp)** · Python, NVIDIA Warp | **1.82x faster zero-damping Euler steps.** Device-side damping check and CUDA-graph-capturable branch skip the implicit solve when damping is zero; 25,329 → 46,086 steps/s on a 200-link chain, damped models unchanged. | [#2121](https://github.com/google-deepmind/mujoco_warp/pull/2121) |
| **[polychrom](https://github.com/open2c/polychrom)** · C++, Python | **2.0-3.1x faster topology simplification.** Fixed knot-changing closing-edge and 2-point ring bugs; conservative spatial grids replace quadratic scans; up to 6,398x faster linking checks. 11 Lean 4 theorems. | [#88](https://github.com/open2c/polychrom/pull/88) |
| **[3DGRUT](https://github.com/nv-tlabs/3dgrut)** · NVIDIA Spatial Intelligence Lab · Python, NumPy | **Upside-down USD export fixed.** O(1)-conditioned normalization rewrite (float32 det(R): 0.9737 → 0.999999985), continuous heading, 12 CI-wired tests. 8 Lean 4 theorems. | [#281](https://github.com/nv-tlabs/3dgrut/pull/281) |

</details>

## Selected work

<p align="center"><a href="https://github.com/Debyte404?tab=repositories&sort=stargazers"><img src="systems.svg" alt="Selected work: LUMENFOLD, Meantendo, Raytracing, and ShadowIntern"></a></p>

<p align="center"><sub><a href="https://github.com/Debyte404/LUMENFOLD">LUMENFOLD</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/Meantendo">Meantendo</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/Raytracing">Raytracing</a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404/randomize-hackthon">ShadowIntern</a></sub></p>

<details>
<summary><b>The four, with links</b></summary>

- **[LUMENFOLD](https://github.com/Debyte404/LUMENFOLD)** · C++17, Python, CMake. Ongoing research: wave-corrected caustics over photon splatting. A fold-aware caustic estimator with a band-local Airy profile and flux-conserving redistribution, benchmarked against PBRT-v4 SPPM, Blender Cycles, and Mitsuba 3. 0.917 correlation vs an independent 810k-ray trace (0.853 SPPM, 0.828 Cycles), 99.9% caustic-core coverage, 36 ms bakes vs 34 s SPPM on one scene, and a co-authored 26-page paper.
- **[Meantendo](https://github.com/Debyte404/Meantendo)** · ESP32, C++, PlatformIO, ESP-NOW, BLE. Low-cost handheld console, BLE controller, and low-latency wireless arcade system: 17 apps/games, sub-2ms ESP-NOW P2P multiplayer, kinematic snapback filtering, Xbox BLE gamepad, GitHub OTA updates, and a zero-buffer line raster engine.
- **[Raytracing](https://github.com/Debyte404/Raytracing)** · Unity, C#, HLSL. GPU raytracer that dispatches compute threads per pixel, builds world-space camera rays, resolves analytic ray-sphere intersections, and streams packed material data through ComputeBuffers.
- **[ShadowIntern](https://github.com/Debyte404/randomize-hackthon)** · React, Three.js, Zustand, TailwindCSS. Hackathon-winning work-simulation game with a Windows 98-style workstation layer, persisted state, burnout, XP/levels, achievements, procedural audio, and a bounded tick loop.

</details>

## Experience

**NovelPedia · KarmicSphere Media Pvt. Ltd.** - Jaipur, India · May 2026 - Aug 2026
*Founding Frontend Lead Engineer*
- Shipped 21+ merged PRs across a production Next.js, React, Django, and PostgreSQL monorepo spanning reader, author-dashboard, and admin-panel applications.
- Delivered homepage/banner systems, glossary/gallery workflows, badge/profile visuals, loading UX, and deployment fixes; debugged upload, scroll, and layout regressions.

**NovelPedia · KarmicSphere Media Pvt. Ltd.** - Jaipur, India · Jul 2025 - Oct 2025
*Junior Software Developer (Intern)*
- Built responsive author-dashboard interfaces with Next.js, TailwindCSS, and Django REST APIs; traced frontend/backend issues and validated fixes across app surfaces.

**Paint Your Story** - Remote · Mar 2025 - Jun 2025
*Software Development Intern*
- Developed MongoDB-backed MERN and Flask modules for authentication, payment, and email workflows with third-party API integrations.

## Range

<p align="center"><a href="https://github.com/Debyte404?tab=repositories"><img src="languages.svg" alt="Language distribution across public source repositories, by bytes, from the GitHub API"></a></p>

<sub>Bytes across public source repositories, refreshed by <code>langs.py</code>. It measures what I write here, not what I land upstream - the C++, Python and Lean work above lives in other people's trees.</sub>

```text
Systems   C, C++, Rust, CUDA, Lean 4, compilers, GPU kernels, Linux, embedded, profiling
Graphics  Compute shaders, raytracing, wave-corrected caustics, Blender, Unity
Product   TypeScript, React, Next.js, Django, PostgreSQL, TailwindCSS, Node.js
Hardware  ESP32, ESP-NOW, BLE, OTA, ST7735, PlatformIO, Arduino
```

## Recognition

- **2nd Place**, The Fest 3.0 Hackathon (RANDOMIZE MUJ), 2026 - for ShadowIntern
- **5th Place**, Neurathon (NIT Silchar), 2026
- **5th Place**, CALL2CODE Hackathon (IEEE SB @ Manipal University Jaipur), 2026
- **Certificate of Recognition**, CodeTantra, Oct 2026 - ESP32 security research and responsible disclosure (CT-SR-2026-010)

---

<p align="center">
<a href="mailto:ankit.byte.404@gmail.com"><b>Email</b></a> &nbsp;·&nbsp; <a href="https://www.linkedin.com/in/ankit-chetri-debyte-910b46300/"><b>LinkedIn</b></a> &nbsp;·&nbsp; <a href="https://debyte.space"><b>debyte.space</b></a> &nbsp;·&nbsp; <a href="https://github.com/Debyte404"><b>GitHub</b></a> &nbsp;·&nbsp; <a href="https://orcid.org/0009-0004-2672-3503"><b>ORCID</b></a>
</p>

<p align="center"><sub>Cat-coded in Jaipur, built with curiosity and a suspicious number of cat tabs open.</sub></p>
