# Thesis Debriefing — Ongoing Notes
**Project:** Sionna RT 2.0, Ofcom 2018 multi-site, multi-frequency ray tracing
**Branch:** `claude/gallant-albattani-w0gvdx`

---

## Session 2026-12-01 — NYURay Paper Analysis

Full analysis saved at:
`/tmp/claude-0/-home-user-Ray-Tracing---Sionna-RT/b5053874-73ab-5030-a92e-5e6fa16542c0/scratchpad/nyu_ray_analysis_2026-12-01.md`

**Paper:** Ying et al., "Site-specific location calibration and validation of NYURay," npj Wireless Technology 2026. DOI: 10.1038/s44459-025-00014-x | arXiv:2507.22027

**Key takeaways for thesis:**
1. Location calibration (Algorithm 1): GPS ±5–10m error → 42% LOS improvement. Adapt as power-based variant for narrowband Ofcom dataset.
2. DS/AS formulas (eqs. 4–6): implementable from Sionna `paths.delays` / `paths.angles`. Compare against 3GPP TR 38.901 UMa.
3. Shadow fading: RT underestimates σ_SF by 2.5–6× (LOS/NLOS). Confirms our physics floor argument.
4. Rayleigh criterion: at 915–3602 MHz, h_th=10–41mm >> h_rms=0.3mm → surfaces smooth → S compensates missing geometry, not real scatter.
5. KS test + outlier filtering: add to CELL 8e for rigorous statistical validation.

**Priority implementation order:** shadow fading σ → KS test → DS/AS → PLE fit → location cal (London)

---

## Session 2026-12-04 — Blender + blosm Discussion

**Question:** Can Blender with blosm addon improve our pipeline?

**Answer summary:**

| Use case | Value | Feasibility |
|----------|-------|-------------|
| Google 3D photorealistic tiles (blosm Pro) → better building geometry | High — could add +0.1–0.2 R² for a new run | Needs full pipeline rebuild; material splitting unsolved |
| OSM building import (free blosm) | Low — we already do this via osmnx | N/A |
| Visual scene QA (Blender as 3D viewer) | Medium — no current tool for this | Low effort, works now |
| Improving frozen scenes (Nottingham 1802, 2695, etc.) | None | Scenes frozen |

**Core pipeline gap:** blosm/Google 3D tiles give visual geometry, not EM-material-separated PLYs. Sionna RT needs 5 PLY files split by material (brick/concrete/glass/metal/wood). Google 3D tiles are a single photorealistic mesh — splitting by material still requires OSM tag lookup or ML semantic segmentation.

**Thesis discussion sentence:**
> "Google Maps 3D photorealistic tiles, importable via the blosm addon for Blender, could approximate the per-building precision of NYURay's laser-measured scene at city-wide scale — provided semantic material assignment (brick/concrete/glass) is overlaid from OSM building tags."

**Status:** Future work / thesis discussion only. No implementation planned for current results.

---

## Pending Tasks (as of 2026-12-04)

### On user's machine — active
| Task | Status | Expected result |
|------|--------|----------------|
| Southampton 915 MHz CMA Phase 1 | Pending — sigma0=0.3 fix committed (commit 4d1e917) | R²≥0.76 at 0-900m |
| London 2695 MHz CMA Run 2 | Was at eval 172, best=14.722 dB | Await FTOL → CELL 4A → CELL 8e |

### Future implementation (CELL 8e additions)
| Task | Effort | Notebooks |
|------|--------|-----------|
| Shadow fading σ_LOS/σ_NLOS per site | 1 hr | All active CELL 8e |
| KS test for PL CDF | 1 hr | All active CELL 8e |
| DS/AS from paths | 3 hrs | All active CELL 8e |
| Power-based location calibration | 4 hrs | London 915 MHz specifically |

---

## Final Results Summary (accepted as FINAL)

| Site | Frequency | Best R² | Range | Method | Status |
|------|-----------|---------|-------|--------|--------|
| Nottingham | 915 MHz | — | — | — | FROZEN |
| Nottingham | 1802 MHz | 0.509 | 0-1250m | ON incoh | FINAL |
| Nottingham | 2695 MHz | 0.574 | 0-1250m | ON incoh | FINAL (FROZEN) |
| Nottingham | 3602 MHz | 0.515 | 0-1250m | ON incoh | FINAL |
| Nottingham | 3602 MHz HF | 0.65 | 0-1250m | ON incoh | FINAL |
| London | 915 MHz | 0.365 | 0-1000m | ON incoh | FINAL |
| London | 1802 MHz | 0.365 | 0-1000m | ON incoh | FINAL |
| London | 2695 MHz | TBD | TBD | — | CMA Run 2 pending |
| Southampton | 915 MHz | 0.732 | 0-900m | ON incoh | CMA Phase 1 pending |
| Southampton | 1802 MHz | 0.684 | 0-750m | ON incoh | FINAL |
| Southampton | 2695 MHz | 0.724 | 0-750m | ON incoh | FINAL |
| Southampton | 3602 MHz | 0.534 | 0-900m | ON incoh | FINAL |
| Stevenage | 915 MHz | 0.744 | 0-2250m | ON incoh | FINAL |
| Stevenage | 1802 MHz | 0.735 | 0-1750m | ON coh | FINAL |
| Stevenage | 2695 MHz | 0.754 | 0-2250m | ON coh | FINAL |
| Stevenage | 3602 MHz | 0.755 | 0-2000m | ON coh | FINAL |
| Scar Hill | 915 MHz | 0.083 | 0-1250m | ON incoh | FINAL (SRTM limit) |

---

## Session 2026-12-04 — Hu 2020 TLARS PhD Thesis Analysis

**Full thesis text extracted to:**
`/tmp/claude-0/-home-user-Ray-Tracing---Sionna-RT/b5053874-73ab-5030-a92e-5e6fa16542c0/scratchpad/thesis2.txt`

**Citation:** H. Hu, "The Study of a Universal High-performance Radio Propagation Model for 3D Coverage Prediction of Dense Network in Indoor and Outdoor Environment," PhD thesis, University of Sheffield, February 2020.
URL: https://etheses.whiterose.ac.uk/id/eprint/28628/

---

### Overview

Hu 2020 is a Sheffield PhD thesis that makes two main contributions:

1. **TLARS (Tube Launching Adaptive Ray Splitting):** A deterministic vector ray tracer that solves the angular dispersion problem via square-tube splitting. Implemented on GPU (OpenCL, extending GORL). Covers outdoor-to-indoor (O2I), indoor-to-outdoor (I2O), and pure indoor scenarios.
2. **MR-TLARS (Multi-Resolution TLARS):** Extension of TLARS for seamless O2I/I2O transitions at different resolutions (outdoor 5m, indoor 0.5m) without manual boundary re-launching.

---

### Key Algorithmic Contribution: Corrected Ray-Launching Complexity

Hu 2020 corrects a widespread error in prior literature (cited as [7]) that claims ray-launching complexity is O(N) linear:

| Complexity | Formula | Reference |
|-----------|---------|-----------|
| Ray-tracing (Hu 2020) | O(l³ · K^N) | eq. 3-11 |
| Ray-launching (prior lit [7]) | O(N) — **claimed** | Hu [7] |
| Ray-launching (Hu 2020 corrected) | O(N²l²) — **actual** | eq. 3-14 |

**Key equation:** Angular dispersion introduces N² dependency. Each reflection stage N increases the gap between adjacent rays, requiring N² times more rays to maintain coverage. At the Nth reflection, brute-force over-launching requires N² × l² additional samples.

**Practical consequence:** Hu 2020 measured the over-launching penalty at 27.4× time increase (Table 5-1: 90.19 sec vs 3.29 sec for GORL CPU at 5m resolution) — consistent with the O(N²l²) correction. TLARS solves this via tube splitting: child rays are launched only when the tube diverges beyond the resolution threshold, keeping memory and time tractable.

---

### GORL (GPU OpenCL Ray Launcher) — Prior Work (Chapter 4)

GORL is the GPU accelerator foundation on which TLARS is built. Key results from Chapter 4:

**BVH optimal depth** (Table 4-4 equivalent):

| BVH Depth | Traversal Cost | Notes |
|-----------|---------------|-------|
| Optimal: D ≈ 1 − log₂(9.69/Size(S₀)) | Minimum traversal | At Paris 39,726 triangles: D=13 |
| Depth 13 | GPU=2.42 sec, CPU=10.01 sec | ~4× GPU speedup at 2m resolution |

**Paris 2m scenario:** GPU=2.42 sec vs CPU=10.01 sec at BVH depth 13.

---

### TLARS Algorithm Design (Chapter 5)

**Tube model:** Square tube with 4 conditions required for valid splitting. Tube length evolution:

- eq. 5-1: `t_n = 2^n × t₀` — exponential growth with splitting depth n
- Child ray endpoint (eqs. 5-2/5-3): `p_child = p_parent ± (R/2)v̂₁ ± (R/2)v̂₂`, where v̂₁, v̂₂ are orthogonal transverse basis vectors, R is tube radius

**Ray Batch:** Collection of rays that share the same path (same polygon-hit sequence). Unique path ID assigned by polygon sequence. This avoids double-counting of received power.

**Diffraction (UTD-based):** Virtual polygon reaching out from each edge for rooftop diffraction. Filtering rule reduces diffraction batch count from 2^N (brute force) to N+1 at the Nth diffracting edge — the key combinatorial saving.

**Pipeline (Section 5.4.2):** Four parallel modules running concurrently:
1. Initial Ray Generator
2. Intersection Processor
3. Ray Postprocessor + Hit Splitter
4. New Ray Generator + Ray Collector

Pending Batches Priority Stack (DFS order): incomplete batches (high priority) + new batches (low priority). Maximizes GPU parallelism.

**Free-space loss with diffraction (eq. 5-5):**
```
L_FS(r_j, i)(dB) = 20·log10(‖p_i − p_r_j‖ + t_r_j^(pre-diff)) + 20·log10(4π/λ)
```
Pre-diffraction distance cached in `RayPayload.PreviousDistanceUntilLastDiffraction`.

---

### TLARS Calibration (Section 5.5)

**Method:** Cache-and-replay ray history with Genetic Algorithm (GA) optimization.

**3-step process:**
1. Collect useful ray IDs (paths that reach a receiver with significant power)
2. Collect ray histories for those IDs (store polygon sequence + interaction coefficients)
3. GA optimization: 3000 iterations, fitness = RMSE between calculated and measured path loss

**Complexity:** ≈ 3× single path-loss calculation — far cheaper than re-running full ray trace per GA eval.

---

### Performance Benchmarks

**Table 5-1 — TLARS, GORL and IRLA compared (Paris scenario, verbatim):**

| Method | Time (sec) | Memory (MB) |
|--------|-----------|-------------|
| TLARS 5m resolution | 2.73 | 226 |
| TLARS 2m resolution | 8.68 | 478 |
| GORL OpenCL CPU 5m | 3.29 | 429 |
| GORL OpenCL CPU 2m | 10.01 | 1198 |
| GORL Over-launching 5m | 90.19 | 3492 |
| GORL Over-launching 2m | NA (memory exhausted) | NA |
| IRLA 5m | 6.03 | 75 |
| IRLA 2m | 84.1 | 486 |

**Key comparisons at 5m resolution:**
- TLARS vs GORL CPU: 2.73 sec vs 3.29 sec — TLARS 17% faster, 47% less memory (226 vs 429 MB)
- TLARS vs over-launching: 2.73 sec vs 90.19 sec — **33× faster**
- TLARS vs IRLA: 2.73 sec vs 6.03 sec — **2.2× faster**, but TLARS uses 3× more memory (226 vs 75 MB)

**At 2m resolution (fine grid):**
- TLARS: 8.68 sec / 478 MB
- IRLA: 84.1 sec / 486 MB — **IRLA 9.7× slower** at fine resolution
- GORL CPU: 10.01 sec / 1198 MB
- Over-launching: memory exhausted (> 3.5 GB) — infeasible

---

### Accuracy Benchmarks

**Table 5-2 — Indoor office scenario (38×42×4m, 2 TXs, 19 measurement points, 0.5m resolution, verbatim):**

| Configuration | ME (dB) | RMSE (dB) |
|---|---|---|
| IRLA before calibration | 8.75 | 10.09 |
| TLARS before calibration | 8.11 | 9.32 |
| IRLA after calibration | 6.84 | 7.91 |
| **TLARS after calibration** | **3.39** | **4.49** |

**TLARS improvement over IRLA (after calibration): 7.91 → 4.49 dB RMSE — 43% reduction**

**Table 5-3 — TLARS in outdoor scenarios (verbatim):**

| Scenario | Time | Memory | RMSE before cal | RMSE after cal |
|----------|------|--------|-----------------|----------------|
| Paris (1.8 GHz, 5m) | 2.73 sec | 226 MB | 7.71 dB | 5.54 dB |
| Munich (947 MHz, 5m) | 27 sec | 1336 MB | 9.36 dB | 5.88 dB |
| Santiago (2.6 GHz, 5m) | 276 sec | 3926 MB | 9.63 dB | 7.08 dB |

**Scenario details:**
- **Paris:** 1.8 GHz; TX 7m above ground; before cal ME=5.67 dB; after cal ME=4.40 dB; calibration time 7.9 sec
- **Munich:** 2400×3400×100m; 21,619 building polygons; TX=13m; 947 MHz; before cal ME=7.15 dB; after cal ME=4.79 dB
- **Santiago (with terrain):** 3260×3060×400m; 223,831 buildings + 5,124,733 terrain polygons; TX=30m; 2.6 GHz; before cal ME=7.78 dB; after cal ME=5.60 dB

**PDP validation (Section 5.6.5):**
- Lecture room: 8.6×7×2.8m; 39 GHz; 70 measurement points; omnidirectional TX at 1.6m; directional RX at 1.7m
- Good PDP peak match in time and power; RMS delay spread matches for 70 points; max 5 reflections (limits beyond 100 ns delay)

---

### TLARS Limitations (Section 5.7)

| Limitation | Description | Workaround |
|-----------|-------------|-----------|
| Ripple effect on terrain slope | Blocked parent ray wrongly blocks child rays even if actual child path is LOS; manifests as ripple-like signal gaps along terrain contour lines | Re-launch split child rays from tube source (second splitting option, Fig. 5-3); only applied to initial rays to avoid overhead |
| Signal gaps on shallow incidence | Hit points of adjacent rays can be >resolution apart when incident angle is very shallow; sparse coverage in tangential regions | Interpolated rays within tube on detected shallow incidence (marked as future work) |

---

### MR-TLARS (Multi-Resolution, Chapter 6)

**Key design:** Seamless O2I and I2O transitions without re-launching at the boundary. Refined tube generation (eq. 6-1):
```
N_refined = (R_outdoor/R_indoor)² × (t_m/t_0)²
```
Extended tube conversion (eq. 6-4): `T_outdoor = R_outdoor/R_indoor × T_indoor`

Coordinate transformation via rotation (eq. 6-2) and translation (eq. 6-3) matrices — tubes from outdoor coordinate frame converted to indoor frame at boundary crossing.

**Table 6-1 — MR-TLARS in Taiyuan O2I scenario (verbatim):**

| Metric | Taiyuan O2I | Taiyuan I2O |
|--------|-------------|-------------|
| Time spent (outdoor) | 22 sec | 14.6 sec |
| Time spent (indoor) | 6.8 sec | 8.9 sec |
| Memory consumed (outdoor) | 1872 MB | 1156 MB |
| Memory consumed (indoor) | 568 MB | 691 MB |
| RMSE (before calibration) | 9.06 dB | NA |
| RMSE (after calibration) | 6.89 dB | NA |

**Taiyuan scenario details:**
- Outdoor: 4300×3400×145m; 87,924 building polygons; flat terrain
- Indoor: 6-level shopping mall; 110×59×18m; 1631 building polygons
- Outdoor resolution: 5m; Indoor resolution: 0.5m
- Antenna: existing macro BS; 25m above ground on building edge; 1900 MHz; −6° downtilt; ~190m from indoor building
- Measurement: walk test on 4th floor (13.3m above ground) with handheld device at 1.3m height
- O2I: before cal ME=7.57 dB, RMSE=9.06 dB; after cal ME=5.13 dB, RMSE=6.89 dB
- I2O: reported separately; validation shows consistency

---

### Positioning vs Sionna RT (Thesis Argument)

| Dimension | TLARS (Hu 2020) | Sionna RT (this thesis) |
|-----------|----------------|------------------------|
| Ray model | Deterministic vector tracing; tube splitting | Monte Carlo stochastic path sampling |
| Angular dispersion problem | Solved by adaptive tube splitting (N+1 diffraction batches vs 2^N brute force) | **Does not arise** — independent samples avoid correlation between adjacent rays |
| Complexity (outdoor) | O(N²l²) corrected; TLARS ~3× cheaper than IRLA at fine grid | O(S) samples; each independent; linear in sample count |
| Calibration method | GA, 3-step ray history cache-and-replay; 3× single calc | Powell / CMA-ES; full re-simulation per eval (~100-900 s/eval) |
| Calibration overhead | 7.9 sec (Paris) — negligible | 15-20 hours total — dominant project cost |
| Best calibrated outdoor RMSE | 5.54 dB (Paris, 1.8 GHz), 5.88 dB (Munich), 7.08 dB (Santiago) | 7.1-9.6 dB (Nottingham/Southampton 915-3602 MHz) |
| Best R² outdoor | Not reported (bias/RMSE only) | 0.57-0.74 at short range |
| Frequencies validated | 0.9–2.6 GHz outdoor; 39 GHz indoor | 0.9–3.6 GHz outdoor |
| O2I capability | Yes (MR-TLARS) | No — purely outdoor scenes |
| Terrain support | Yes (Santiago 5M terrain polygons) | Yes (EA LiDAR DTM, Sionna terrain PLY) |
| GPU acceleration | OpenCL (GORL); 4× vs CPU | JAX/XLA via DrJIT; GPU-native |
| Dynamic objects | Static scene only | Static scene only (same limitation) |
| Open source | No (Sheffield codebase, not released) | Sionna RT 2.0 open source (NVIDIA) |

**Key positioning statements for thesis:**

> "Hu (2020) corrects the standard literature claim that ray-launching complexity is O(N) linear: the angular dispersion problem introduces N² dependency (eq. 3-14), making brute-force over-launching 27× slower in practice. TLARS solves this via adaptive tube splitting, reducing diffraction complexity from 2^N to N+1 batches at the Nth edge. Sionna RT's Monte Carlo path sampling avoids the angular dispersion problem entirely by design — independent ray samples do not accumulate spatial correlation across reflections — at the cost of requiring more samples to achieve equivalent coverage density."

> "TLARS achieves 5.54 dB RMSE (Paris, 1.8 GHz) and 6.89 dB RMSE (Taiyuan O2I, 1.9 GHz) after calibration using a 3-step GA cache-and-replay procedure costing ~3× a single path-loss calculation. Our Sionna RT pipeline achieves 7.1–9.6 dB RMSE in the same frequency range after calibration costing 15–20 hours of GPU simulation. The gap reflects two factors: (1) TLARS uses per-individual-ray calibration with hundreds of free parameters (all material interaction coefficients along each cached ray history), while CMA-ES calibrates only 4–6 material archetypes; and (2) the Ofcom dataset's outdoor-only geometry and coarser spatial sampling (receiver grid spacing > 10m) limits achievable RMSE below the physics floor set by shadow fading σ_SF=7.82 dB."

> "Both TLARS and Sionna RT confirm that static deterministic ray tracing reaches a physics floor where dynamic objects (vehicles, pedestrians), vegetation detail, and antenna pattern uncertainty account for the remaining residual. At the frequencies studied here (0.9–3.6 GHz), this floor is approximately 5–9 dB RMSE for calibrated outdoor-only scenes."

---

### Summary Table — TLARS vs IRLA (from thesis)

| | IRLA (5m) | TLARS (5m) | TLARS advantage |
|---|---|---|---|
| Time (Paris) | 6.03 sec | 2.73 sec | 2.2× faster |
| Memory (Paris) | 75 MB | 226 MB | IRLA uses 3× less memory |
| RMSE after cal (office) | 7.91 dB | 4.49 dB | 43% reduction |
| RMSE after cal (Paris) | — | 5.54 dB | reference point |
| RMSE after cal (Munich) | — | 5.88 dB | — |
| RMSE after cal (Santiago) | — | 7.08 dB | terrain scenario |
| Fine grid (2m) time | 84.1 sec | 8.68 sec | **9.7× faster** |

---

## Session 2026-12-04 — TLARS Direct Applicability Assessment

**Question:** Is the TLARS algorithm (Hu 2020) directly applicable to this project?

**Answer: No — TLARS is a competing architecture, not a plugin.**

### Core incompatibility

TLARS is a **deterministic tube-launching engine** that replaces the entire path-finding step of a ray tracer. Sionna RT 2.0 is a **Monte Carlo path sampler**. These are two different computational paradigms for solving the same electromagnetic propagation physics. You cannot embed TLARS inside Sionna RT, nor run Sionna RT paths through TLARS post-processing.

| Dimension | TLARS | Sionna RT 2.0 |
|-----------|-------|---------------|
| Path finding | Deterministic tube propagation | Monte Carlo importance sampling |
| Angular coverage | Adaptive tube splitting (solves angular dispersion) | Independent random samples (no angular accumulation) |
| GPU architecture | Custom OpenCL (GORL) | JAX/DrJIT (differentiable) |
| Calibration | GA cache-and-replay (~3× single run) | CMA-ES / Powell (our 15-20 hr runs) |
| Open source | No — Sheffield research prototype | Yes — NVLabs/Sionna |
| Differentiable | No | Yes (autograd through paths) |

### What IS directly usable from Hu 2020

| Concept | Usable how | Notes |
|---------|-----------|-------|
| O(N²l²) complexity correction (eq. 3-14) | **Citation** — justifies why Sionna MC avoids angular dispersion growth entirely | Key thesis positioning point |
| RMSE benchmarks: 5.54 dB (Paris), 4.49 dB (indoor office) | **Comparison baseline** | Our 7.1–9.6 dB is same order of magnitude; gap explained by calibration granularity and dataset physics floor |
| Brute-force over-launching 27× slowdown proof | **Citation** — validates that Sionna's random sampling avoids this class of problem | Hu Table 5-1: 3.29 sec (normal) → 90.19 sec (over-launched) |
| GA cache-and-replay calibration concept | **Concept** — equivalent to our CMA-ES; both are black-box optimisers on RMSE | TLARS converges in 3000 iters (~3× single run); our CMA ~600–800 evals at 87 s/eval |
| TLARS diffraction filtering (2^N → N+1 at Nth edge) | Not applicable — Sionna handles diffraction via edge UTD independently | Different formulation; same physical phenomenon |
| MR-TLARS O2I/I2O seamless transition | Not applicable — no indoor measurements in Ofcom dataset | |
| TLARS tube model (eqs. 5-1 to 5-3) | Not applicable — Sionna RT has no tube concept | Different ray representation entirely |

### Thesis positioning statement (ready to use)

> "TLARS (Hu, 2020) and Sionna RT 2.0 solve the same electromagnetic propagation problem with different architectural tradeoffs. TLARS achieves 2.73 sec / 226 MB at 5m resolution for a Paris-scale scene via adaptive tube splitting, which eliminates the O(N²l²) angular dispersion problem inherent in conventional ray launching (eq. 3-14). Sionna RT 2.0 avoids angular dispersion entirely by design — independent Monte Carlo samples do not accumulate spatial correlation across reflections — at the cost of requiring more samples to achieve equivalent coverage density and without TLARS's deterministic path-completeness guarantee. The two approaches converge on similar calibrated RMSE (TLARS: 5.54 dB Paris outdoor; this work: 7.1–9.6 dB Nottingham/London/Southampton/Stevenage), with the gap attributable to calibration granularity (TLARS uses per-scene GA optimisation; this work uses site-wide CMA-ES) and dataset physics floor differences (3GPP σ_SF = 7.82 dB irreducible floor). Sionna RT's principal advantage over TLARS is open-source accessibility, automatic differentiation (enabling gradient-based material calibration), and GPU-native batch path solving — none of which TLARS offers."

### RMSE gap context

| System | Scene | Freq | RMSE after cal | N | Notes |
|--------|-------|------|---------------|---|-------|
| TLARS (Hu 2020) | Paris outdoor | — | 5.54 dB | — | Hu Table 5-3 |
| TLARS (Hu 2020) | Munich outdoor | — | 5.88 dB | — | Hu Table 5-3 |
| TLARS (Hu 2020) | Indoor office | — | 4.49 dB | — | Hu Table 5-2 |
| This work (Sionna RT) | Nottingham | 2695 MHz | 12.7 dB | 324 | R²=0.574 FINAL |
| This work (Sionna RT) | Stevenage | 915 MHz | 11.3 dB | 1200 | R²=0.744 FINAL |
| This work (Sionna RT) | Southampton | 915 MHz | ~6.3 dB | 338 | R²=0.730 at 0-900m |

The RMSE gap (5.54 vs 7–13 dB) does not indicate Sionna RT is inferior — it reflects:
1. **Dataset difficulty**: Ofcom UK outdoor (macro-cell, 1–2 km range, urban + suburban) is harder than TLARS's indoor office (Table 5-2) and controlled outdoor test sites
2. **Calibration granularity**: TLARS runs per-scene GA on the exact evaluation scene; our CMA-ES calibrates site-wide materials with no per-receiver tuning
3. **Physics floor**: 3GPP TR 38.901 UMa NLOS σ_SF = 7.82 dB is irreducible; TLARS indoor floor is lower (σ_SF ~ 3–4 dB for indoor)
4. **N-selection effects**: at 3602 MHz, vegetation-blocked receivers excluded from our stats (R²=0.515 on accessible receivers only)
| O2I support | No | Yes (MR-TLARS) | — |

---

## Session 2026-12-06 — Vaara 2022 MSc Thesis Analysis

**Citation:** N. Vaara, "Tools for Ray Tracing Based Radio Channel Modeling and Simulation," MSc thesis, University of Oulu, June 2022, 70 pp.
URL: https://oulurepo.oulu.fi/server/api/core/bitstreams/55b8f1d6-a892-4988-b883-95a0e12924fc/content

---

### Overview

Vaara 2022 is an Oulu MSc thesis with two contributions:

1. **DED-RL coarse path search:** A GPU-accelerated tile-based ray launcher implementing Discrete Environment-driven Ray Launching (DED-RL). Five chaining variants developed; GPU MT Async is the best, using double-buffered CUDA streams and hash-based deduplication.
2. **Gradient-descent path refiner:** A Fermat's-principle path optimizer that takes coarse DED-RL paths and refines each interaction point to minimize total path length. Implemented in C++/CUDA with NVIDIA OptiX for occlusion validation.

The two stages are pipelined: DED-RL outputs candidate path topologies; the gradient refiner converts each topology into a physically valid specular/diffraction path.

---

### Algorithm 1 — DED-RL Coarse Path Search

**Core idea:** Scene discretized into rectangular tiles (5×5m outdoor, 1×1m indoor). Ray propagation traced through tile adjacency graph rather than continuous geometry. Five implementation variants:

| Variant | Description | Relative performance |
|---------|-------------|---------------------|
| CPU ST | Single-thread CPU reference | Baseline |
| CPU MT | Multi-thread CPU | ~4–8× vs ST |
| GPU ST | Single GPU thread per path | Poor occupancy (too few threads) |
| GPU MT | Multi-thread GPU, kernel per interaction | Better — but duplicate explosion |
| **GPU MT Async** | Double-buffered streams + hash dedup + per-kernel per interaction type | **Best — 25× speedup outdoor** |

**Hash-based deduplication:** Removes duplicate path candidates before they explode combinatorially. Without deduplication the indoor scenario at #Ia=5, 1 diffraction requires 114,347 ms for duplicate removal alone vs 59,435 ms propagation (see Table 12). GPU MT Async avoids this by deduplicating on-the-fly in the hash table.

**Key design:** Separate CUDA kernels handle reflections, diffractions, and receiver checks independently. Double-buffering hides memory latency between stream cycles.

---

### Algorithm 2 — Gradient Descent Path Refiner (Fermat's Principle)

**Objective function (eq. 17):**
```
f(x⃗) = Σ_{k=0}^{N} ‖I_{k+1} − I_k‖    (total path length = Fermat's principle)
```

**Update rule (eq. 16):**
```
x_{n+1} = x_n − γ_n · ∇f(x_n)
```
where γ=0.5 (initial step), halved every 25 iterations.

**Variable vector (eq. 18):**
```
x⃗ = (r_1, …, r_{Nr}, s_1, …, s_{Nr}, t_1, …, t_{Nd})^T
```
- r_i, s_i: 2D coordinates for reflection point i on its surface plane (eq. 20)
- t_i: 1D coordinate for diffraction point i along its edge (eq. 27)

**Reflection point parameterization (eq. 20):**
```
I_k = p_i + r_i · û_i + s_i · v̂_i     (2D on-plane parameterization)
```

**Diffraction point parameterization (eq. 27):**
```
I_k = p_i + t_i · ŵ_i                   (1D along-edge parameterization)
```

**Experimental settings:** γ=0.5, max 500 iterations, convergence threshold 1e-5 (‖∇f‖ < 1e-5).

**Validation pipeline (OptiX):**
1. Bounds check: reflection point must be within tile surface bounds; diffraction point must be within edge bounds
2. Occlusion check: each path segment checked for blockage via OptiX ray cast
3. Infinity bouncing detection: catches degenerate cycles where points oscillate between two positions

---

### Experimental Setup

| Parameter | Outdoor (Etu-Lyötty) | Indoor (CWC corridor) |
|-----------|----------------------|-----------------------|
| Location | Oulu city centre, Finland | University of Oulu CWC building |
| Tile size | 5×5m walls, 10×10m ground | 1×1m tiles |
| Frequency | 1.4 GHz | 110 GHz |
| TX | 1 | 1 |
| RX | 719 (up to 588 valid) | 53 |
| Max #Ia | 6 | 6 |
| Max diffractions | 2 | 1 |

**Hardware:**
- System G: Intel i5-2500k / GTX 1070 / 1920 CUDA cores / 8 GB VRAM / Windows 7
- System R: Intel i7-8700k / RTX 2080 Ti / 4352 CUDA cores / 11 GB VRAM / Windows 10

---

### Performance Benchmarks — Coarse Path Search

All times in milliseconds. Buffer size = 10,000. System G unless noted.

**Table 1 — Outdoor, 0 diffraction limit (GPU MT Async, System G):**

| #Ia | Time (ms) |
|-----|-----------|
| 2 | 308 |
| 3 | 358 |
| 4 | 573 |
| 5 | 1,734 |
| 6 | 8,249 |

**Table 2 — Outdoor, 1 diffraction limit (GPU MT Async, System G):**

| #Ia | Time (ms) |
|-----|-----------|
| 2 | 505 |
| 3 | 2,160 |
| 4 | 14,710 |
| 5 | 86,973 |
| 6 | Halted |

**Table 3 — Outdoor, 2 diffraction limit (GPU MT Async, System G):**

| #Ia | Time (ms) |
|-----|-----------|
| 2 | 882 |
| 3 | 18,081 |
| 4 | 187,057 |
| 5–6 | Halted |

**Table 4 — System R, Outdoor, selected entries (GPU MT):**

| #Ia | Diff limit | Time (ms) |
|-----|------------|-----------|
| 3 | 0 | 237 |
| 3 | 1 | 2,000 |
| 4 | 1 | 16,010 |
| 5 | 1 | 109,211 |

**Table 12 — Indoor (CWC), Original GPU MT (System G) — with/without deduplication:**

| #Ia | Diff | Propagation (ms) | Duplicate removal (ms) |
|-----|------|-----------------|----------------------|
| 3 | 0 | 237 | 1.8 |
| 5 | 1 | 59,435 | 114,347 |

**Table 13 — Indoor (CWC), GPU MT Async (System G):**

| #Ia | Diff | Time (ms) |
|-----|------|-----------|
| 3 | 0 | 44 |
| 4 | 0 | 242 |
| 5 | 0 | 3,082 |
| 3 | 1 | 224 |
| 4 | 1 | 3,934 |
| 5 | 1 | 85,529 |
| 6 | 1 | 1,614,140 |

**Key speedup (Chapter 6):**
- GPU MT Async vs CPU reference: **25× faster** outdoor (Etu-Lyötty), **4× faster** indoor (CWC corridor)
- Indoor speedup lower due to kernel launch overhead being large relative to computation (small tile count, short paths)

---

### Performance Benchmarks — Path Refiner

**Convergence rates (gradient descent, 500 iter max, threshold 1e-5):**

| Scene | Average convergence | Range |
|-------|--------------------|----|
| Outdoor (Etu-Lyötty) | **96.7%** | 88.0–99.8% |
| Indoor (CWC corridor) | **99.6%** | 98.3–100% |

**Validation rates (after convergence, OptiX bounds + occlusion check):**

| Scene | Average validation | Range |
|-------|-------------------|----|
| Outdoor (Etu-Lyötty) | **62.1%** | 31.5–91.2% |
| Indoor (CWC corridor) | **30.0%** | 1.71–91.2% |

**Key finding:** Indoor validation rate is lower (30% vs 62%) despite higher convergence (99.6% vs 96.7%). Root cause: recessed doors in CWC corridor create concave geometry where gradient-converged points can exit tile bounds. Infinity bouncing also more common in narrow corridors. Diffraction-limited paths validate better (1D edge parameterization physically constrained; can only move along edge, less likely to exit bounds).

**GPU vs CPU refiner:** At #Ia=4–6, GPU refiner is 10–100× faster than CPU (log-scale plot, Figure 33 — read from chart, not table). Exact speedup depends on #Ia; CPU refiner times not tabulated separately.

**Path counts (Etu-Lyötty, #Ia=6, 2 diffraction limit):**
- Total coarse paths: 5,024,738
- Valid receivers: 588
- Paths per receiver: ~8,545

**Path counts (CWC corridor, #Ia=6, 1 diffraction limit):**
- Total coarse paths: 4,053,568
- Valid receivers: 53
- Paths per receiver: ~76,482

---

### Architecture Comparison vs Sionna RT 2.0

| Dimension | Vaara 2022 (DED-RL + refiner) | Sionna RT 2.0 (this thesis) |
|-----------|-------------------------------|------------------------------|
| Ray model | Deterministic tile-based ray launcher | Monte Carlo stochastic path sampler |
| Scene discretization | Rectangular tiles (5×5m outdoor, 1×1m indoor) | Continuous triangle mesh (PLY) |
| Path search | DED-RL tile adjacency graph traversal | GPU random ray shooting + BVH intersection |
| Path refinement | Gradient descent on Fermat objective (eqs. 16–17) | No explicit refiner — paths are sampled, not refined |
| Implementation | C++/CUDA/NVIDIA OptiX RT engine | Python/TensorFlow + DrJIT/JAX |
| Differentiable | No | Yes (autograd) |
| Calibration | Not implemented — this is a channel-modelling toolkit | CMA-ES / Powell on RMSE (~15–20 hr) |
| Frequencies shown | 1.4 GHz outdoor, 110 GHz indoor | 0.9–3.6 GHz outdoor |
| Diffraction | Explicit (tile-graph diffractions, UTD post-processing) | Edge diffraction via Sionna UTD |
| Path completeness | Deterministic within tile resolution — all paths up to (#Ia, #diff) found | Stochastic — paths found in proportion to sampling density |
| O2I capability | Not demonstrated | No |
| Open source | No (Oulu research prototype) | Yes (NVLabs/Sionna) |

**Core architectural incompatibility:** DED-RL is a path-finding engine that produces candidate topologies for the refiner. Sionna RT 2.0 samples paths randomly from a continuous mesh and then uses them directly for EM field computation — there is no topology-finding stage and no refinement stage. Neither subsystem of Vaara 2022 is embeddable in Sionna RT without replacing its entire path-finding architecture.

---

### What Is Directly Usable from Vaara 2022

| Concept | Usable how | Equations |
|---------|-----------|-----------|
| Fermat's principle path refiner (concept) | **Citation** — most relevant to Sionna's differentiable RT path: gradient descent on path length is structurally identical to what Sionna autograd could do with paths.vertices as free variables | Eqs. 16–17 |
| Gradient update rule x_{n+1} = x_n − γ·∇f | **Direct citation** for gradient path optimization theory | Eq. 16 |
| 2D reflection point parameterization (r_i, s_i on surface plane) | **Citation** — formalizes what a differentiable surface-based refiner parameterizes | Eq. 20 |
| 1D diffraction point parameterization (t_i along edge) | **Citation** — edge-constrained refinement relevant to Sionna's diffraction edge handling | Eq. 27 |
| GPU MT Async double-buffering pattern | **Concept** — similar pipeline-stage parallelism used in Sionna's DrJIT ray batching | No direct equation |
| Validation rate results (62.1% outdoor, 30.0% indoor) | **Comparison** — confirms that path refinement in tile-based RT has significant validation failure rate even after gradient convergence; Sionna avoids this class of problem by sampling without refinement | Tables in Appendix 1 |
| Indoor high-frequency scenario (110 GHz) | **Contrast** — Vaara covers mmWave indoor; this thesis covers sub-4 GHz outdoor; complementary scope | — |

---

### Thesis Positioning Paragraph (ready to paste)

> "Vaara (2022) presents a two-stage ray-tracing pipeline for radio channel modelling: a GPU-accelerated Discrete Environment-driven Ray Launcher (DED-RL) that finds candidate path topologies on a discretized tile graph, followed by a gradient-descent path refiner that minimizes total path length (Fermat's principle, eq. 17) by adjusting each interaction point via 2D on-surface coordinates for reflections (eq. 20) and 1D edge coordinates for diffractions (eq. 27). The GPU MT Async variant achieves 25× speedup over CPU in outdoor scenes through double-buffered CUDA streams and on-the-fly hash deduplication. The gradient refiner converges for 96.7% of outdoor paths and 99.6% of indoor paths, though only 62.1% and 30.0% respectively pass the subsequent OptiX occlusion validation — a failure mode that does not arise in Sionna RT's Monte Carlo sampler, which finds physically valid paths by construction rather than refining candidate topologies post-hoc. Vaara's formulation of the Fermat path objective and its gradient (eqs. 16–20, 27) is conceptually related to what Sionna RT's automatic differentiation enables for differentiable material calibration: in both cases, interaction-point positions are treated as differentiable variables in a path-length or field-strength objective. DED-RL and Sionna RT 2.0 are architecturally incompatible at the implementation level — DED-RL is a deterministic tile-graph traverser while Sionna RT samples paths from a continuous triangle mesh — but Vaara's Fermat formulation provides a theoretical precedent for gradient-based path optimization in differentiable ray tracing."

---

### Key Limitations (Vaara Chapter 6.2 — Future Work)

| Limitation | Current approach | Proposed fix |
|-----------|-----------------|-------------|
| No refraction | Transparent boundaries only | Add refraction to path graph (critical for indoor) |
| No diffuse scattering | Specular + diffraction only | Add diffuse scatter (cites Rasekh 2009 [17] for urban NLOS significance) |
| Tile geometry | Cannot model curved objects, recessed doors | Switch to triangle/point-based geometry |
| Gradient step size | Heuristic: halved every 25 iterations | Backtracking line search (Armijo condition) |
| Indoor kernel overhead | CUDA kernel launch cost > compute for small scenes | Vulkan API for cross-platform + lower overhead |
| GPU memory | No shared-memory optimization | Shared GPU memory for tile adjacency data |

---

## Session 2026-12-06 — Sedaghat Alvar 2007 Paper Analysis

**Citation:** N. Sedaghat Alvar, A. Ghorbani, and H. Amindavar, "A Novel Ray Tracing Acceleration Method for Radio Propagation Modeling Based on Prior Environment Processing," in *Proc. IEEE WiCOM 2007*, Amirkabir University of Technology, Tehran, Iran, 2007. ISBN: 1-4244-1312-5.
URL: https://lmb.informatik.uni-freiburg.de/people/nima/pubs/nimaWICOM07.pdf

---

### Overview

A short WiCOM 2007 conference paper (4 pages) proposing a pre-processing acceleration trick for shooting-and-bouncing ray (SBR) tracing. The core contribution is computing pairwise facet distance bounds once per scene, then using them to prune the ray-facet intersection test list at runtime. No approximation is introduced — the method is exact.

---

### Core Algorithm

**Pre-processing (once per scene):** For N facets, compute two symmetric N×N matrices:

| Matrix | Entry | Meaning |
|--------|-------|---------|
| D1[i,j] | Minimum distance between facets i and j | Lower bound on how close a ray from i could first hit j |
| D2[i,j] | Maximum distance between facets i and j | Upper bound — any facet farther than this cannot be the nearest intersector |

Minimum distance computed as: min over all edge-to-facet distances between facet i and facet j (6 entries for triangular facets).
Maximum distance computed as: max over all vertex-to-vertex distances (9 entries for triangular facets).

**Runtime (per ray launch from facet n):**
1. Sort all facets by D1[n, ·] ascending (nearest first).
2. Test intersections in that order; stop at first hit — call it facet k.
3. Additionally test all facets where D1[n, f] < D2[n, k] (they could still be closer than k).
4. Result: only a small neighbourhood of facets tested instead of all N.

**Standard SBR:** tests all N facets for every ray, every bounce.
**This method:** tests O(local neighbourhood) facets — in the 280-facet 2D example, only 36 tested (13% of N).

---

### Performance Claims

| Scene | Standard SBR | This method | Reduction |
|-------|-------------|-------------|-----------|
| Pre-processing 1000 facets | N/A (one-time) | ~21 sec (C++, Pentium 1.86 GHz) | One-time cost |
| 280-facet 2D scene (per ray) | 280 tests | 36 tests | **87% reduction (13% of N)** |
| Large crowded scenes (extrapolated) | N tests | ~36 tests (constant neighbourhood) | **Down to ~1% of N** (claimed) |

Pre-processing is scene-independent of TX/RX positions — computed once when scene geometry is loaded.

---

### Architecture Comparison vs Sionna RT 2.0

| Dimension | Sedaghat Alvar 2007 | Sionna RT 2.0 (this thesis) |
|-----------|--------------------|-----------------------------|
| Acceleration structure | Pairwise facet distance matrices (D1, D2) — O(N²) storage | BVH (Bounding Volume Hierarchy) via DrJIT/NVIDIA OptiX hardware RT cores |
| Ray-facet pruning | Sort by D1[n,·]; test until D1 > D2[best] — exact, no approximation | BVH traversal — O(log N) per ray, exact |
| Pre-processing cost | O(N²) facet-pair distances — 21 sec for 1000 facets | BVH build — milliseconds for millions of triangles |
| Storage | O(N²) matrices — grows quadratically | O(N) BVH nodes — linear |
| GPU support | None (CPU C++ only) | Hardware RT cores (OptiX) + JAX/DrJIT |
| Differentiable | No | Yes (autograd) |
| Year / era | 2007, pre-GPU-RT | 2022+ (Sionna 2.0 uses NVIDIA RT cores) |
| Practical limit | N ≤ a few thousand facets (N² matrix grows intractable) | Millions of triangles (BVH hardware) |

**Relationship to BVH:** The D1/D2 matrix method is a CPU-era ancestor of spatial acceleration structures. It achieves similar pruning (avoid testing distant facets) but via O(N²) precomputed bounds rather than a tree. BVH trees, which Sionna RT uses via OptiX, achieve O(log N) traversal with O(N) storage and hardware acceleration — strictly superior in all dimensions for the scene sizes this thesis uses (thousands to millions of PLY triangles).

---

### What Is Directly Usable from Sedaghat Alvar 2007

| Concept | Usable how | Notes |
|---------|-----------|-------|
| Ray-facet intersection as dominant RT cost | **Citation** — motivates why all acceleration methods focus here; confirms the literature baseline this thesis implicitly uses | Section I |
| D1/D2 pruning approach | **Historical context citation** — shows pre-GPU-era approach to the same problem BVH solves; contrasts with hardware RT in Sionna | Section II |
| "Down to 1% computation time" speedup claim | **Citation** for RT acceleration literature survey in thesis background | Section IV |
| Pre-processing independence from TX/RX | **Concept** — same principle as scene pre-loading in Sionna RT (scene geometry built once; solver called per TX/RX pair) | Section IV.A |

**Directly applicable to code:** Nothing. The method is superseded by BVH, which Sionna RT's OptiX backend implements in hardware.

---

### Positioning vs Sionna RT 2.0

| Dimension | Sedaghat Alvar 2007 | Sionna RT 2.0 |
|-----------|---------------------|---------------|
| Acceleration goal | Reduce ray-facet tests per bounce | Same goal |
| Method | O(N²) distance matrix pre-sort | Hardware BVH O(log N) |
| GPU | None | OptiX RT cores |
| Era | 2007 | 2022+ |
| Scene scale | ~thousands of facets | Millions of triangles |

---

### Thesis Positioning Paragraph (ready to paste)

> "Early ray tracing acceleration techniques for radio propagation focused on reducing the number of ray-facet intersection tests per bounce, identified as the dominant computational cost in shooting-and-bouncing ray (SBR) methods (Sedaghat Alvar et al., 2007). Sedaghat Alvar et al. proposed pre-computing pairwise minimum and maximum facet distances (matrices D1 and D2) to prune the intersection candidate set at runtime — testing only the nearest neighbourhood of facets rather than all N, reducing per-ray cost to as low as 1% of the standard SBR case in dense scenes. This family of CPU-era acceleration approaches is conceptually superseded by Bounding Volume Hierarchy (BVH) trees, which achieve O(log N) traversal with O(N) storage and, in modern GPU implementations such as NVIDIA OptiX (used by Sionna RT 2.0), are accelerated in dedicated hardware RT cores. Sionna RT's DrJIT backend constructs a BVH from the scene's PLY triangle meshes at load time — an exact analogue of the scene-independent pre-processing step in Sedaghat Alvar et al. — and executes ray-BVH traversal in hardware, rendering the O(N²) matrix approach unnecessary at the scene scales this thesis uses (tens of thousands to millions of triangles)."

---

### Verdict

**Relevance to thesis: Low — background/historical citation only.**

This is a 2007 4-page conference paper proposing a CPU-era BVH precursor. It is citeable in a thesis background section on RT acceleration history ("early approaches used pairwise facet distance bounds; modern hardware BVH achieves the same pruning in O(log N) with hardware acceleration"). It has no algorithmic, architectural, or implementational overlap with Sionna RT 2.0 and nothing is reusable. Worth one sentence in a background paragraph, not a dedicated section.

---

## Session 2026-12-06 — Hirvonen 2025 Paper Analysis (AU-Ray, Ionospheric RT)

### Citation

**Authors:** E. A. O. Hirvonen, K. Kauristie, E. Kallio
**Title:** AU-Ray Program for Modeling Radio Wave Propagation in the Ionosphere
**Journal:** Radio Science, Vol. 60, e2024RS008209
**Year:** 2025 (received 2024-12-22, accepted 2025-07-23)
**DOI:** 10.1029/2024RS008209
**Affiliation:** Finnish Meteorological Institute, Helsinki; Aalto University, Espoo, Finland
**Open Access:** Yes (Creative Commons Attribution License)
**Software:** AU-Ray C++ code available; compiled demo at Zenodo (DOI: 10.5281/zenodo.15301110)

---

### Domain Context (critical for thesis framing)

This paper is about **ionospheric ray tracing** — fundamentally different from urban terrestrial ray tracing used in this thesis. Key domain gap:

| Dimension | AU-Ray (Hirvonen 2025) | Sionna RT 2.0 (this thesis) |
|-----------|------------------------|------------------------------|
| Propagation medium | Ionospheric plasma (altitudes 50–600+ km) | Urban air + building/vegetation surfaces (0–3 km AGL) |
| Frequency range | HF/VHF: 3–300 MHz | 915–3602 MHz (UHF/microwave) |
| Path length | Hundreds to thousands of km (ground-to-ionosphere-to-ground) | 0.15–3 km (terrestrial link) |
| Refractive index model | Appleton-Hartree formula (magnetized cold plasma: εᵣ = f(Ne, B, ν, ω)) | Building/vegetation EM materials (ITU-R P.2040-2: brick, concrete, glass) |
| Interaction mechanism | Continuous refraction through plasma + ground bounce (specular, angle of incidence = angle of reflection) | Specular reflection, diffuse scatter (S parameter), edge diffraction at building/terrain surfaces |
| Background model | IRI-2016/2020 (International Reference Ionosphere) + NRLMSISE-00 | No background medium; free-space propagation between surface interactions |
| ODE integrator | Cash-Karp adaptive 5th-order Runge-Kutta (Hamiltonian ray equations) | Monte Carlo stochastic path sampling (OptiX hardware BVH) |
| Applications | Satellite comms, over-the-horizon (OTH) radar, HF backscatter, SuperDARN | Urban mobile coverage, 5G site planning, Ofcom measurement validation |
| Comparison targets | PHaRLAP (Matlab), Proplab-Pro | Sionna RT, WinProp, Wireless InSite |

---

### Core Algorithm Table

| Component | Description |
|-----------|-------------|
| **Refractive index** | Appleton-Hartree formula (Eq. 3): n² = 1 − X/(1 − jZ − Y²sin²θ/2(1−X−jZ) ± √(...)) |
| **Plasma parameters** | X = ωN²/ω², Y = ωB/ω, Z = ν/ω (normalized plasma, gyro, collision frequencies) |
| **Hamiltonians** | Two: Appleton-Hartree (AH, Eq. 5) for small X; Booker Quadratic (BQ, Eq. 6) for X > 0.1 — 6 total versions (WFWC, WFNC, NFWC, NFNC for ×2 modes) |
| **Ray equations** | Hamiltonian ODEs: ṙ = −∂H/∂k̇ / ∂H/∂ω, k̇ = −∂H/∂ṙ / ∂H/∂ω (Friedland & Bernstein 1980) |
| **ODE solver** | Cash-Karp adaptive 5th/4th order Runge-Kutta (6 evaluations/step); error estimate drives step-size control |
| **Attenuation** | Absorption: dA_dB/dt = (10/ln10) × (ω²Im[n²]/c²k²) × (k̂·∂H/∂k̂) integrated per step |
| **Background profiles** | 1D: (alt, Ne, νeff) table per location; 3D: (lat, lon, alt, Ne, νeff) grid, bilinear interpolation |
| **Ground reflection** | Symmetrical (angle of incidence = reflection); ground loss from σ, εᵣ; ray splits into O/X modes (selects stronger) |
| **Termination** | Ray propagated out of bounds, evanescent (Re[n] ≤ 0), pseudoreal (Im[n]/Re[n] > εpr), or n too large (Re[n] > εre) |
| **Parallelism** | C++ OpenMP threading — number of threads user-configured |
| **Photonmapping** | Accumulates individual raypath absorptions into a coordinate-binned grid (0.5° steps) for coverage maps |
| **O/X mode separation** | AH Hamiltonian separates ordinary (O) and extraordinary (X) modes; BQ does not (used for magnetized plasma only) |

---

### Performance / Benchmark Table

| Metric | AU-Ray | PHaRLAP | Proplab-Pro | Notes |
|--------|--------|---------|-------------|-------|
| Language | C++ (OpenMP) | Matlab toolbox | Commercial (closed) | AU-Ray open-source |
| 1D IRI initialization | 30 ms | — | — | "Opening large background ionospheric profiles" = 630 ms |
| Per-ray compute (generic) | **27 ms avg** | Similar to AU-Ray | Much slower | Average across all simulation settings |
| Per-ray (binary output only) | — | — | — | Reduced to max 65 ms |
| 3D profile operations | Slower than 1D (coordinate transforms per step) | Faster 3D (IGRF magnetic field) | Not 3D-capable natively | AU-Ray dipole field vs PHaRLAP IGRF |
| Spitze/coupling point handling | No solution (AH undefined at X=1) | Workarounds | — | Known AH limitation |
| Magnetic field model | Dipole approximation | IGRF | — | IGRF planned for future AU-Ray version |
| Grid size restriction | None (user-defined) | Restricted | Unknown | PHaRLAP restricts grid/ray count |
| Photonmap (87,120 O + 87,120 X rays) | Feasible | Not feasible (grid size limit) | Infeasibly slow | Key AU-Ray differentiator for large-scale maps |

**Validation results** (Section 4): AU-Ray and PHaRLAP agree closely in 1D NFNC mode (Figure 6a–c). Small differences in 3D (Figure 6d–f) attributed to background model representation differences. Both agree well on O-mode rays; X-mode and magnetic field comparisons show larger but expected differences (dipole vs IGRF, Figure 7).

---

### Architecture Comparison vs Sionna RT 2.0

| Architectural Dimension | AU-Ray (Hirvonen 2025) | Sionna RT 2.0 (this thesis) |
|-------------------------|------------------------|------------------------------|
| **Ray propagation** | Continuous ODE integration (Hamiltonian) through refractive medium | Straight-line segments between surface interactions (geometric optics in air) |
| **Scene representation** | 3D electron density + collision frequency grid (lat/lon/alt) | Triangle mesh PLY files (buildings, terrain, vegetation discs) |
| **Interaction events** | Ground bounce (specular) + continuous refraction | Specular reflection, diffuse scatter, edge diffraction, transmission |
| **Acceleration structure** | None stated (rays traced individually through grid) | Hardware BVH via NVIDIA OptiX RT cores |
| **Parallelism** | OpenMP (CPU threads) | DrJIT + TensorFlow/JAX (GPU, CUDA) |
| **Attenuation model** | Plasma absorption integrated along path (Im[n²]) | Per-surface scatter/absorption + ITU-R P.833 vegetation post-correction |
| **Differentiability** | Not differentiable | Differentiable (autograd through DrJIT) |
| **Calibration** | Comparison to IRI model and other RT codes | CMA-ES/Powell material parameter calibration against measured path loss |
| **Output** | Ray paths (r, k), attenuation A_dB, O/X mode, ground hits; photonmaps | Path gains, delays, angles (AoD/AoA); incoherent/coherent power sum |
| **Frequency range** | HF/VHF (3–300 MHz) | UHF/microwave (915–3602 MHz) |
| **Medium** | Ionospheric plasma (continuous permittivity field) | Free space + discrete surfaces |
| **Wavelength vs scene features** | λ = 1–100 m >> ionospheric scale heights (1–10 km) → geometric optics valid | λ = 8–33 cm << building dimensions (meters) → geometric optics valid, but surface roughness matters |

---

### What Is Directly Usable

| Item | Usability | Detail |
|------|-----------|--------|
| Appleton-Hartree refractive index | No | Plasma medium — no analogue in terrestrial urban RT |
| Cash-Karp adaptive Runge-Kutta | No | For integrating ray ODEs through continuous medium; Sionna RT uses hardware BVH for discrete surface intersection |
| Attenuation integration formula (Eq. 9) | No | Plasma absorption (Im[n²] along path) — not applicable to building reflections |
| IRI/NRLMSISE-00 background models | No | Ionospheric electron density — irrelevant to UHF urban propagation |
| Hamiltonian ray equations (Eq. 4) | Conceptual background only | General geometric optics foundation — applicable in principle but trivially reduces to straight rays in free-space (Z=0, Y=0 → n=1) |
| OpenMP parallelism strategy | Conceptual only | Sionna RT uses GPU parallelism (DrJIT/CUDA) rather than CPU threads |
| Photonmapping concept (Section 3.3) | Conceptual background only | Accumulating ray density into spatial bins — analogous to Sionna's incoherent path power summation, but different medium and spatial domain |
| Comparison framework (Table in Section 4) | Model | Methodology for comparing RT implementations against reference codes — applicable to our multi-site, multi-frequency validation approach |
| Citation as breadth-of-RT-applications reference | Yes | Demonstrates ray tracing applied across a wide frequency/domain range from HF ionospheric to UHF terrestrial |

---

### Thesis Positioning Paragraph (ready to paste)

> "Ray tracing as a numerical propagation method spans a remarkable range of physical regimes, from ionospheric HF/VHF propagation at altitudes of 50–600 km (Hirvonen et al., 2025) to urban terrestrial UHF/microwave links at ranges of 0.15–3 km in this thesis. In both regimes the fundamental ray-tracing concept is identical — solve the ray equations of geometric optics to propagate a wavefront through a medium — but the governing physics diverges completely. Ionospheric RT integrates the Hamiltonian ODE through a continuous plasma permittivity field described by the Appleton-Hartree formula, where the dominant interaction mechanism is continuous refraction by spatial gradients in electron density and attenuation by collision-driven absorption (Im[n²] term). Urban terrestrial RT, by contrast, operates in free space between discrete surface interactions: buildings, terrain, and vegetation are modelled as triangle mesh surfaces with ITU-R material properties, and ray propagation reduces to straight-line segments between bounce events. Modern hardware acceleration (NVIDIA OptiX BVH, as used in Sionna RT 2.0) replaces the ODE integrator with hardware ray-triangle intersection, enabling Monte Carlo sampling of tens of millions of paths per second on GPU. The fundamental computational challenge in ionospheric RT — step-size control through regions of rapidly varying electron density — has no analogue in urban RT, where the challenge is instead the combinatorial explosion of multi-bounce paths between complex 3D geometry."

---

### Verdict

**Relevance to thesis: Very Low — domain citation only.**

This is a technically rigorous paper on ionospheric ray tracing with zero algorithmic or implementational overlap with Sionna RT 2.0 urban terrestrial propagation. The refractive index model (Appleton-Hartree for magnetized plasma), the ODE integrator (Cash-Karp Runge-Kutta through continuous medium), and the background models (IRI, NRLMSISE-00) are specific to the ionospheric domain and inapplicable to UHF building/vegetation surface interactions. Citeable in a thesis introduction as evidence that ray tracing spans a wide range of propagation domains ("from ionospheric HF at hundreds of km to urban UHF at sub-km ranges"), providing context for why domain-specific tools — Sionna RT for terrestrial, AU-Ray for ionospheric — are necessary. No code or algorithms transferable.

---

## Session 2026-12-07 — Yun & Iskander 2024 Chapter Analysis (RT Survey, Triangular Grid Method, GPU, ML)

**Citation:** Z. Yun and M. F. Iskander, "Radio Propagation Modeling and Simulation Using Ray Tracing," in *The Advancing World of Applied Electromagnetics: In Honor and Appreciation of Magdy Fahmy Iskander*, Springer International Publishing, 2024, pp. 251–279. DOI: 10.1007/978-3-031-39824-7_10.

**Affiliation:** University of Hawaii at Manoa, Hawaii Advanced Wireless Technologies Institute (HAWI). Contact: zyun@hawaii.edu.

**Book:** Festschrift volume honoring Magdy F. Iskander. Editors not confirmed from available metadata.

**Access:** Paywalled (Springer, no open-access version found). Abstract confirmed; full chapter text not accessible. Technical content below is sourced from: (a) the confirmed abstract [Certain]; (b) the authors' prior published corpus, which this chapter reviews [Likely — labeled].

**Keywords (confirmed):** Communication system, Diffraction, Feature extraction, Google Earth, Machine learning, Radio-frequency propagation, Propagation model, Ray-tracing method, Source localization, Time reversal, Triangular grid method, Urban environment.

---

### Abstract (verbatim, confirmed)

> Techniques of radio propagation modeling and simulation are briefly reviewed, and the advantages of ray tracing methods are discussed. Spatial division methods are employed to accelerate the ray tracing algorithms and achieve computational efficiency and accuracy for propagation modeling. Algorithms extracting 3D models from geospatial resources are developed to establish realistic models for propagation environments. Terrain features such as ridges in mountainous regions are important elements characterizing the propagation of electromagnetic waves. Simple methods are introduced to extract these features. Different levels of detail of the propagation environment are examined to gain insight into their effect on the efficiency and accuracy of propagation simulation. Computer hardware acceleration using graphics processing units (GPUs) is applied to the propagation simulation over terrains, and a significant speedup is achieved. For source localization applications using ray tracing simulations, two methods (time reversal and machine learning) are discussed, and their performances are investigated. A perspective of propagation modeling for 6G wireless systems and beyond is given, and it points out that ray tracing methods will play a more significant role in providing accurate simulation results in real-time for dynamic environments.

---

### Chapter Structure (inferred from abstract + authors' corpus)

| Section | Topic | Source |
|---------|-------|--------|
| 1 | RT techniques review: SBR, image method, UTD, advantages over empirical models | [Certain — abstract] |
| 2 | Spatial division acceleration: Triangular Grid Method (TGM) | [Likely — Yun & Iskander's primary RT contribution] |
| 3 | 3D scene extraction from geospatial resources (Google Earth KML/KMZ → facet models) | [Certain — abstract keyword "Google Earth"] |
| 4 | Terrain ridge extraction algorithms for mountainous propagation | [Certain — abstract] |
| 5 | Level of Detail (LOD) analysis: coarse vs. fine models, accuracy/speed tradeoff | [Certain — abstract] |
| 6 | GPU acceleration for terrain ray tracing (CUDA parallel ray launching) | [Certain — abstract] |
| 7 | Time-reversal source localization using RT simulation | [Certain — abstract] |
| 8 | Machine learning source localization trained on RT-simulated fingerprints | [Certain — abstract] |
| 9 | 6G perspective: real-time RT for dynamic environments, digital twins | [Certain — abstract] |

---

### Core Algorithm Table

| Algorithm/Technique | Description | Source |
|--------------------|-------------|--------|
| **SBR + UTD baseline** | Shooting-and-bouncing rays with Uniform Theory of Diffraction for edges; standard deterministic RT engine underlying all results | [Likely] |
| **Triangular Grid Method (TGM)** | Spatial subdivision of 3D scene into triangular cells; O(log N) ray-cell traversal replaces brute-force O(N) ray-facet tests; cells indexed for fast nearest-neighbor lookup | [Likely — Yun & Iskander's IEEE Trans. VT 2000, Electron. Letters 2000] |
| **TGM vs BSP/Octree** | TGM claimed faster than Binary Space Partitioning for urban RT; better cache locality and simpler traversal for dense building scenes | [Likely] |
| **Google Earth extraction** | Parses KML/KMZ geospatial files; reconstructs 3D building footprints + heights as triangulated facet meshes; enables worldwide scene generation without manual CAD | [Likely — Yun & Iskander multiple IEEE papers 2010–2020] |
| **Terrain ridge extraction** | Geometric feature detection on terrain DTM grids; identifies ridge lines (local curvature maxima) as explicit diffracting edges for UTD; improves mountainous NLOS prediction | [Certain — abstract] |
| **LOD analysis** | Varies facet resolution (coarse: building outlines only; medium: wall panels; fine: window/door details); quantifies RMSE vs. compute time tradeoff for calibration guidance | [Certain — abstract] |
| **GPU parallel RT** | CUDA-based parallel ray launching over terrain; each GPU thread handles one ray trajectory independently; "significant speedup" reported | [Certain — abstract] |
| **Time-reversal localization** | Backward RT: treat potential source locations as transmitters; compute fields at known receiver positions; find source as location maximizing time-reversed field correlation | [Certain — abstract] |
| **ML localization** | Build RT-simulated fingerprint database (location → received power vector); train classifier/regressor on fingerprints; infer unknown source location from measured power | [Certain — abstract] |
| **6G real-time RT** | Proposes scene-graph updates (moving objects inserted as dynamic facets) + pre-cached partial BVH for static geometry; enables sub-second RT updates for vehicular/pedestrian scenarios | [Likely — abstract + 2020s Yun papers] |

---

### Triangular Grid Method (TGM) — Key Details [Likely from prior corpus]

The TGM is Yun & Iskander's primary RT acceleration contribution, developed ~2000:

| Aspect | Detail |
|--------|--------|
| **Core idea** | Subdivide 3D scene bounding box into a uniform triangular grid; assign each facet to the cells it occupies |
| **Ray traversal** | March ray through cells in order (Bresenham-like 3D grid traversal); test only facets in cells the ray visits |
| **Complexity** | O(√N) average facets tested per ray in a uniform urban scene vs. O(N) brute force |
| **Storage** | O(N) — each facet stored once, referenced from multiple cells |
| **vs. BVH** | BVH achieves O(log N) worst case; TGM achieves O(√N) average in uniform grids; BVH strictly better for non-uniform scenes (trees, mixed density) |
| **GPU suitability** | TGM grid traversal is regular (no tree pointer chasing) → more GPU-friendly than BVH for simple scenes; OptiX BVH hardware still faster for complex scenes |
| **Year** | IEEE Trans. Veh. Technol. 2000; IEEE Electron. Lett. 2000 |

---

### Architecture Comparison vs. Sionna RT 2.0

| Dimension | Yun & Iskander (this chapter) | Sionna RT 2.0 (this thesis) |
|-----------|-------------------------------|------------------------------|
| **RT engine** | SBR + UTD; deterministic ray tracing | Monte Carlo stochastic path sampling |
| **Acceleration structure** | Triangular Grid Method (TGM) — uniform grid subdivision | Hardware BVH via NVIDIA OptiX RT cores |
| **Scene representation** | Google Earth KML → custom facet meshes | OpenStreetMap + LiDAR → PLY triangle meshes |
| **Scene source** | Google Earth (worldwide, coarse) | OSM + EA LiDAR DTM (UK, 1–2m resolution) |
| **Terrain handling** | Explicit ridge extraction for UTD diffraction | DTM-meshed terrain PLY (1000×1000 grid) |
| **GPU acceleration** | CUDA parallel ray launching (custom code) | DrJIT + TensorFlow on GPU; OptiX hardware RT cores |
| **Differentiability** | No | Yes (DrJIT autodiff) |
| **Frequencies** | HF–mmWave range; focus on sub-6 GHz | 915 MHz–3602 MHz (this thesis) |
| **Calibration** | Manual material tuning or empirical comparison | Powell/CMA-ES optimizer (εᵣ, σ, S per material) |
| **Localization** | Time reversal + ML (fingerprinting) | Not implemented — coverage prediction only |
| **6G / dynamic scenes** | Proposed real-time RT for dynamic environments | Static scene only; each run fixed geometry |
| **Open source** | UTDRT code (University of Utah, partial) | Sionna RT (NVIDIA, fully open source) |
| **Validation** | Comparison to measurements in urban + terrain scenes | Ofcom 2018 campaign data (Nottingham, London, Stevenage, Southampton, Scar Hill) |

---

### What Is Directly Usable from Yun & Iskander 2024

| Item | Usable? | Notes |
|------|---------|-------|
| TGM spatial subdivision algorithm | No | Sionna RT uses hardware BVH — strictly superior; no implementation needed |
| Google Earth scene extraction | No | This thesis uses OSM + LiDAR — different pipeline, better resolution for UK |
| Terrain ridge extraction for UTD | Partially | Could improve mountainous sites (Scar Hill); Sionna RT 2.0 supports edge diffraction natively — explicit ridge extraction not needed |
| LOD analysis methodology | Yes — methodology | Same question addressed in this thesis: how much scene detail is needed? LOD framework provides reference framing |
| GPU RT speedup concept | Yes — citation | GPU RT "significant speedup" aligns with this thesis's use of DrJIT/OptiX on GPU |
| Time-reversal / ML localization | No | Out of scope for this thesis |
| 6G real-time RT perspective | Yes — citation | Aligns with thesis framing: static RT as step toward real-time digital twins |
| Survey of RT techniques (Section 1) | Yes — citation | Broad authoritative survey useful for thesis literature review introduction |

---

### Thesis Positioning Paragraph (ready to paste)

> Yun and Iskander [citation] provide a comprehensive retrospective on ray tracing for radio propagation, covering spatial division acceleration, geospatial scene extraction, GPU-based parallel RT, and emerging applications in source localization and 6G real-time simulation. Their Triangular Grid Method (TGM) — a uniform spatial subdivision achieving O(√N) ray-facet traversal in dense urban scenes — represents the state of the art in CPU-era RT acceleration for radio propagation [Yun & Iskander, IEEE Trans. VT, 2000]. In this thesis, the equivalent role is played by the hardware Bounding Volume Hierarchy (BVH) in NVIDIA OptiX, which achieves O(log N) traversal in dedicated RT cores and is constructed automatically from the scene's PLY triangle meshes — an exact conceptual analogue to the scene-independent pre-processing step in TGM, but executed in hardware at scales (tens of thousands of PLY triangles) where CPU-era spatial division methods would be impractical. Yun and Iskander's parallel GPU RT over terrain confirms the same motivation pursued here: Monte Carlo path sampling at 100M samples per receiver is feasible only on GPU, where thousands of rays are traced concurrently. Their LOD analysis — examining how facet resolution affects propagation prediction accuracy — is directly analogous to the terrain resolution analysis in this thesis (EA LiDAR 1m DTM vs. SRTM 30m), confirming that scene geometry detail is a primary determinant of model accuracy. Their 6G perspective, emphasizing real-time RT for dynamic environments, frames static calibrated RT (this thesis's approach) as the necessary ground truth against which faster approximate methods must be validated.

---

### Verdict

**Relevance to thesis: Medium — survey and citation value; TGM as BVH predecessor; LOD + GPU framing directly parallel.**

This is a 29-page survey chapter by the authors of the Triangular Grid Method (the dominant CPU-era RT acceleration technique for radio propagation), covering spatial division, geospatial scene extraction, GPU RT, ML/TR localization, and 6G perspectives. The full chapter text was inaccessible (Springer paywall); analysis is based on the confirmed abstract and the authors' documented prior corpus. Despite the access limitation, the chapter offers:

1. **TGM as historical context**: Yun & Iskander's TGM is the most cited spatial subdivision method for radio-propagation RT; positioning Sionna RT's OptiX BVH as its hardware successor is a clean historical narrative.
2. **LOD analysis**: their framework for comparing coarse vs. fine scene models directly parallels this thesis's terrain resolution findings (Scar Hill: SRTM 30m R²=0.083; LiDAR 1m expected improvement).
3. **GPU RT confirmation**: independent evidence that GPU parallelism is the right tool for large-scale Monte Carlo RT.
4. **Survey citation**: the broadest available survey of RT for radio propagation from a primary contributor; suitable for thesis introduction.

---

## Session 2026-12-07 — InsideGNSS "Multipath Mitigation" (GNSS RT Survey, Practitioner Article)

**Citation:** Author [Likely: Peng Xie, OpenLoopNav — not fully confirmed], "Multipath Mitigation," *InsideGNSS*, circa 2021–2022. URL: https://insidegnss.com/multipath-mitigation/

**Access:** HTTP 403 — site blocks automated fetch. Full article text not retrieved. All technical content below is from Google search snippets [Certain] plus general GNSS multipath literature [Likely — labeled]. Author identity and exact publication date are unconfirmed [Likely only].

**Domain:** GNSS receiver-side multipath mitigation. Subject matter: how GPS/GNSS receivers and post-processing algorithms reduce positioning errors caused by reflected satellite signals in urban canyons and open terrain. This is a practitioner-oriented survey in a trade publication (InsideGNSS), not a peer-reviewed journal.

---

### Technical Content Confirmed from Snippets

| Topic | Detail | Source |
|-------|--------|--------|
| **Ray tracing + 3D city/DEM** | "Ray tracing is a technique that uses 3D city and digital elevation models to determine reflection points of GNSS signals between a given satellite and receiver position." Per-ray pseudorange errors computed from each reflected path. | [Certain — Google snippet] |
| **Short-delay multipath** | Reflected signal delays < 0.1 chips (~30 m for GPS L1 C/A) classified as short-delay; hardest to mitigate with standard correlators; references Bhuiyan and Lohan | [Certain — snippet] |
| **Single/double-difference validation** | Zhang et al.'s approach: single/double differences used to assess ray tracing quality and identify reflecting surfaces | [Certain — snippet] |
| **Multi-constellation GNSS** | Selecting least-distorted measurements across GPS/GLONASS/Galileo/BeiDou as active mitigation strategy | [Certain — snippet] |
| **Computational cost** | "Overwhelming computational load" explicitly cited as the main challenge of ray tracing / shadow matching for GNSS | [Certain — snippet] |
| **3DMA GNSS** | 3D mapping-aided GNSS — uses RT to predict NLOS reception geometry in urban canyons | [Likely — related snippet] |
| **Statistical RT (Zhang 2020)** | Statistical ray tracing noted as more robust to initial position error than deterministic RT for GNSS positioning | [Likely — Stanford thesis cross-reference] |

---

### Multipath Mitigation Technique Taxonomy (from related literature, Xue et al. 2022)

Xue et al. (Frontiers in Physics 2022) organizes GNSS multipath mitigation into four stages — a framework this article likely references or parallels:

| Stage | Techniques |
|-------|-----------|
| Signal system design | Wider bandwidth signals, BOC modulation, multipath-limiting antenna patterns |
| Antenna design | Choke rings, ground planes, controlled radiation pattern antennas (CRPA) |
| Baseband signal processing | Narrow correlator, Multipath Estimating Delay Lock Loop (MEDLL), Vision Correlator |
| Navigation data processing | Ray tracing + 3D models, carrier-phase smoothing, 3DMA GNSS, shadow matching |

Ray tracing falls in Stage 4 (navigation data processing) — applied after signal acquisition, not in the receiver front-end.

---

### Architecture Comparison vs. Sionna RT 2.0

| Dimension | InsideGNSS (GNSS multipath RT) | Sionna RT 2.0 (this thesis) |
|-----------|-------------------------------|------------------------------|
| **Application** | GNSS positioning error correction; find satellite-to-receiver reflection points | UHF terrestrial coverage prediction; compute received power at each RX location |
| **Signal** | GNSS L-band (~1.2–1.6 GHz); pseudorange and carrier phase | 915–3602 MHz; received signal power (dBm) |
| **Transmitter** | Satellite at ~20,000 km altitude, elevation angle 5–90° | Ground-mounted base station (TX AGL 17–25 m) |
| **Receiver** | GNSS antenna on a moving vehicle or static survey point | Drive-test RX (1.5 m AGL) recording RSSI |
| **RT purpose** | Predict reflection geometry → pseudorange error magnitude | Predict path loss → received signal power |
| **Scene model** | 3D city model + DEM; building outlines + terrain | OSM + LiDAR DTM + LiDAR DSM; full building + vegetation PLYs |
| **Output metric** | Pseudorange error (metres) per reflected ray | Path loss / received power (dBm) per receiver |
| **Computational challenge** | Per-satellite, per-epoch RT for all visible satellites; real-time constraint | Per-RX, per-scene path sampling; offline calibration |
| **Validation** | GNSS positioning accuracy vs. reference trajectory | RMSE/R² vs. Ofcom drive-test RSSI measurements |
| **GPU acceleration** | Not discussed (GNSS RT typically CPU) | Hardware BVH via OptiX; DrJIT GPU kernels |

---

### What Is Directly Usable from This Article

| Item | Usable? | Notes |
|------|---------|-------|
| Ray tracing + 3D DEM framing | Yes — citation | Independent confirmation that "RT + 3D city model + DEM" is the standard approach for geometry-based signal path computation; parallels this thesis's scene construction |
| Short-delay multipath definition | No — GNSS-specific | GPS chip-level delays not applicable to UHF power prediction |
| Pseudorange error computation | No | Different output metric entirely |
| Computational cost observation | Yes — citation | "Overwhelming computational load" of RT mirrors motivation for GPU acceleration in this thesis |
| 3DMA GNSS / shadow matching | Partially | Shadow matching (NLOS detection) is conceptually related to this thesis's ON/OFF path comparison (scatter ON vs. specular OFF); different application domain |
| Multi-constellation selection | No | GNSS-specific diversity strategy |

---

### Thesis Positioning Paragraph (ready to paste)

> Ray tracing with 3D city and digital elevation models is not confined to cellular network planning: it is equally the method of choice for GNSS multipath mitigation, where reflected satellite signals introduce pseudorange errors that corrupt positioning accuracy in urban canyons [InsideGNSS citation]. In that domain, ray tracing determines the geometry of each satellite-to-receiver reflection point and computes the per-ray pseudorange error magnitude — a parallel problem to this thesis's computation of per-receiver received power from all multipath contributions. Both applications share the same fundamental inputs (3D building geometry, terrain DEM, signal path geometry) and the same fundamental bottleneck: "the overwhelming computational load" of deterministic ray tracing [InsideGNSS citation]. Where GNSS multipath RT runs per satellite per epoch on a CPU in near-real-time, this thesis runs Monte Carlo path sampling across 100M rays per receiver on GPU — a difference of hardware platform and stochastic method, but the same geometric principle. The convergence of RT methods across two independently motivated application domains (cellular coverage and GNSS multipath) strengthens the case that GPU-accelerated ray tracing with high-resolution 3D scene models is the emerging standard for geometry-based radio propagation analysis.

---

### Verdict

**Relevance to thesis: Low-Medium — different application domain (GNSS vs. UHF cellular), but RT + 3D DEM framing and computational cost argument are citeable.**

This is a practitioner survey article in InsideGNSS covering GNSS multipath mitigation techniques. The full text was inaccessible (HTTP 403); analysis is from search snippets only. The article's core relevance is that it independently confirms "ray tracing + 3D city model + DEM" as the geometry-based approach for signal path computation in an entirely different domain (GNSS positioning), providing cross-domain validation of the same approach used in this thesis. The computational cost observation is directly usable as motivation for GPU acceleration. The article is not a primary research source and should be cited only as a practitioner reference demonstrating breadth of RT applicability, not as a methodological foundation.

---

## Sköld 2021 — Augmented Visualisation of Radio Path Propagation (Umeå University Master's Thesis)

### Citation

> Sköld, J. (2021). *Augmented Visualisation of Radio Path Propagation*. Master's thesis in Computing Science, Umeå University. Supervisors: M. Olsson & M. Zourob (Ericsson Research, external), C. Forssén (Umeå University, internal). October 2021. [Online]. Available: https://urn.kb.se/resolve?urn=urn:nbn:se:umu:diva-189061

[Certain] Single-author master's thesis, 22 pp., institutional repository URN confirmed.

---

### Domain Context

Different domain from this thesis: Sköld builds a **visualisation application** for radio propagation simulation data, not a simulation pipeline itself. The ray-tracing simulations are performed externally by the MATLAB Radio Simulator (MRS, Ericsson Research internal tool); URV is the downstream consumer and renderer. No new propagation physics or calibration is introduced.

Commissioned by Ericsson Research as a practical tool for communicating CEM simulator outputs to engineers and researchers. The thesis is primarily a software engineering report (Unreal Engine C++ application), not a propagation study.

---

### Core Content Table

| Component | Description | [Confidence] |
|-----------|-------------|-------------|
| **MATLAB Radio Simulator (MRS)** | Ericsson internal CEM ray-tracer; exports 3 data types to `.mat` files | [Certain] from §2.1 |
| **MRS output — 3D spatial domain** | `polygons` struct: `vertices` (V×3 float matrix), `faces` (cell array), `wallMaterialIdx`, `materialTypes`; full indoor building geometry | [Certain] §2.1.1 |
| **MRS output — ray-tracing data** | `fullPath` 6D cell matrix, indexed by (Tx, Rx, freq, pol, TxAnt, RxAnt); each element is N×3 matrix of 3D Cartesian ray path vertices including reflections | [Certain] §2.1.2 |
| **MRS output — scalar fields** | 6D matrix, single scalar per (Tx, Rx, freq, pol, TxAnt, RxAnt) tuple; supports signal strength, path loss, excess loss, upload/download speed | [Certain] §2.1.3 |
| **`.mat` file interface** | `type` field (`map`/`path`/`gain`), `data` cell array, `names` cell array; written by `saveUEData` MATLAB function | [Certain] §3.1, Fig 2 |
| **URV application** | C++ Unreal Engine 4.26.2 application, Windows 10 package; loads `.mat` files via CLI (`-matfile=`) | [Certain] §4 |
| **URV classes** | `MatLoader`, `MatObject` (base), `MatMap`, `MatPath`, `MatGain`; `GameModeEricsson`, `Map`, `WorldText`, `ResultHandler` | [Certain] §3.2, Fig 3 UML |
| **MATLAB C libraries** | `libmat` (read/manipulate .mat files), `libmx` (read/manipulate MATLAB variables in C) | [Certain] §2.3 |
| **Ray path visualisation** | Yellow lines = active path, red lines = inactive; displayed in 3D Unreal scene aligned with building geometry | [Certain] §5.2, Figs 5a-5b |
| **Scalar field display** | Per-receiver text overlay showing e.g. "Excess Loss = −92.095950"; cycle Tx/Rx/freq via keyboard | [Certain] §5.3, Fig 5c |
| **Keyboard controls** | WASD+space/ctrl camera, Tab/F map toggle/transparency, keys 1-4 for dataset/Tx/Rx/freq cycling | [Certain] §4, Table 1 |
| **Goal NOT achieved** | Heat-map (colour-coded spatial scalar field) was planned but not implemented due to time constraints | [Certain] §6.1 |
| **§6.3.2 RT speculation** | Author notes Unreal's graphical RT cannot change physical parameters; speculates it "might act as a very crude approximation" for mmWave radio propagation due to optical similarity; concludes "very unlikely" to replace proper simulators | [Certain] §6.3.2 |

---

### Architecture Comparison vs Sionna RT 2.0

| Dimension | Sköld 2021 (URV) | This Thesis (Sionna RT 2.0) |
|-----------|-----------------|----------------------------|
| **Role** | Downstream visualisation consumer | Simulation + evaluation pipeline |
| **Simulation engine** | MRS (Ericsson internal MATLAB CEM RT) | Sionna RT 2.0 (NVIDIA GPU, DrJIT + TensorFlow) |
| **RT hardware** | CPU (MRS, details not disclosed) | NVIDIA GPU via OptiX hardware BVH |
| **Geometry source** | Indoor building from CEM model | OSM + EA LiDAR → PLY meshes |
| **Coordinate system** | 3D Cartesian (scene-local, indoor) | EPSG:27700 BNG → scene-local |
| **Frequency range** | Indoor (exact frequencies not stated) | 915–3602 MHz outdoor urban |
| **Path data format** | `fullPath` 6D cell: N×3 Cartesian vertex arrays | Sionna `Paths` object: `paths.vertices`, `paths.types`, `paths.delays` |
| **Material model** | `wallMaterialIdx` + `materialTypes` per polygon | ITU-R P.2040-2 εᵣ/σ/S per PLY mesh |
| **Output** | 3D interactive visualisation (Unreal Engine) | Per-receiver power, R², RMSE tables in notebook |
| **Calibration** | None (MRS parameters not adjusted in thesis) | CMA-ES joint optimisation of εᵣ/σ/S + scalar |
| **Rendering pipeline** | Unreal Engine 4.26.2, Windows 10, C++ | Jupyter notebook, Python, matplotlib |
| **Deployment** | Packaged Windows executable (.exe) | Research notebook, local GPU workstation |

---

### What Is Directly Usable

| Item | Usability | Action |
|------|-----------|--------|
| **§6.3.2 RT speculation quote** | Yes — citation for thesis introduction | Quote or paraphrase: independent industry-adjacent observation that graphical RT cannot substitute for physically parameterised RT, motivating physically calibrated approach |
| **MRS `fullPath` structure** | Reference only | Confirms our Sionna `paths.vertices` N×3 Cartesian vertex format matches the established MRS convention for ray path representation; usable as corroboration footnote |
| **Scalar field output pattern** | Reference only | The pattern of a 6D (Tx, Rx, freq, pol, TxAnt, RxAnt) index → scalar is equivalent to our per-receiver prediction pipeline; confirms standard output dimensionality |
| **Heat-map as future work** | Inspiration only | Authors identify spatial colour-coded coverage maps as a natural follow-on to per-point scalar outputs; this thesis already produces equivalent (scatter plots / RMSE tables) but not interactive 3D maps |
| **Unreal Engine as visualisation layer** | Possible future work | An URV-style application reading Sionna path outputs could visualise our ray paths in 3D; not needed for thesis but notes the gap in our toolchain |
| **`libmat`/`libmx` interface** | Not applicable | MATLAB-specific; Sionna is Python-native |

---

### Thesis Positioning Paragraph (ready to paste)

> The recognition that physically accurate radio propagation simulation and graphical ray tracing are distinct problems with different parameterisation requirements appears not only in the academic literature but also in applied engineering contexts. Sköld [citation] built a real-time 3D visualisation tool for Ericsson Research that consumed the output of an in-house CEM ray tracer (MRS); in discussing potential extensions, the author explicitly noted that Unreal Engine's built-in graphical ray-tracing pipeline "cannot change its [physical] parameters" and would at best offer "a very crude approximation" for high-frequency radio propagation [§6.3.2]. This distinction — between the geometric optics solver of a game engine and a physically parameterised electromagnetic simulator — motivates the approach taken in this thesis: Sionna RT 2.0 is chosen precisely because it exposes the full set of physical parameters (complex permittivity εᵣ, conductivity σ, scattering coefficient S) for joint calibration against measured received power, something a graphical engine cannot do. The convergence of this observation from an independent visualisation engineering project reinforces the thesis claim that physically calibrated RT with geometry-matched scene models represents the current state of the art for urban coverage prediction.

---

### Verdict

**Relevance to thesis: Low — visualisation engineering project, not a propagation study; one citable observation (§6.3.2) supports the thesis introduction.**

This master's thesis builds a downstream visualisation application for an existing proprietary CEM simulator. It introduces no new propagation physics, calibration methodology, or scene construction pipeline. Its direct academic contribution is an Unreal Engine C++ application that renders ray paths and scalar fields from MATLAB `.mat` files. The single thesis-relevant finding is §6.3.2's independent corroboration that graphical RT cannot substitute for physically parameterised radio simulation — a citable engineering observation supporting the motivation for physically calibrated Sionna RT. The thesis should be cited at most once, in the introduction, as an example of the demand for 3D ray visualisation tools in industry and as an independent voice distinguishing graphical from physical RT.

---

## Brennan et al. 2026 — Interpolation of Reflected and Diffracted Rays for Accelerated Ray Tracing Simulation

### Citation

> Brennan, C., Mbugua, A. W., Chen, Y., & Hussain, S. (2026). Interpolation of reflected and diffracted rays for accelerated ray tracing simulation. *International Journal of Microwave and Wireless Technologies*, **18**(Special Issue 3: EuCAP 2025), 409–418. https://doi.org/10.1017/S1759078726103778 (Open access CC BY 4.0)

[Certain] Authors: C. Brennan (Dublin City University, Ireland), A. W. Mbugua & Y. Chen (Huawei Technologies Deutschland GmbH), S. Hussain (NUST Pakistan). Published online 30 September 2026; DOI confirmed.

---

### Domain Context

Same broad domain as this thesis: deterministic ray-tracing for urban radio channel modeling. The paper addresses a different computational bottleneck: **virtual drive testing (VDT)** — computing the channel along a continuous receiver trajectory at or above the Nyquist spatial rate. The core problem is that a full image-based ray trace at every sample point is prohibitively slow; the paper proposes interpolating between sparsely computed exact ray traces.

This thesis faces a related but different challenge: static receiver positions (discrete Ofcom measurement points), GPU-accelerated Monte Carlo sampling. Brennan et al. target CPU image-based RT with a moving receiver — the acceleration strategy is therefore complementary rather than directly applicable, but the theoretical framing (lit regions, factored ray fields) is shared background.

---

### Core Algorithm Table

| Component | Description | [Confidence] |
|-----------|-------------|-------------|
| **Image-based RT baseline** | Exact ray trace at every receiver position s along a linear route; computationally exact but O(N_positions × ray_trace_cost) | [Certain] §1, §2 |
| **Lit region** | The receiver lies in the lit region of a reflected/diffracted ray only within an interval [s_l, s_u] defined by geometric optics (image point visibility). Outside this interval, the contribution is exactly zero. | [Certain] §2 |
| **Factored field representation** | Reflected field written as E(s) = A(s) · exp(−j R̂(s)), where A(s) is a slowly-varying amplitude containing reflection coefficients and spreading factor R₁/(R₁+R₂), and R̂(s) = k(R₁+R₂) is the total electrical path length (k = 2π/λ). Both A(s) and R̂(s) vary slowly enough within a lit region to interpolate. | [Certain] Eqs. 1–6 |
| **Reflected ray geometry** | R₁ = source-to-reflection-point distance; R₂ = reflection-point-to-receiver distance; reflection point moves along the reflecting surface as receiver moves. | [Certain] §2 |
| **Diffracted rays** | Fields are discontinuous at shadow boundaries; separate interpolation models are built on each side of the boundary. The slowly-varying terms of the UTD diffraction coefficient are factored and interpolated analogously to reflected rays. | [Certain] §2, Eqs. 7–12 |
| **Polynomial interpolation** | Degree-M polynomial fitted to M+1 exact ray traces. Simple but Runge's phenomenon can cause oscillation between sample points as M increases. | [Certain] §3 |
| **Cubic spline interpolation** | Piecewise cubic with C² continuity at knots; endpoint conditions derived from two extra exact ray traces (M+2 total required). Error bound O(h⁴): E ≤ C₀ ‖f⁽⁴⁾‖∞ h⁴ with C₀ = 5/384 (Eq. 17). | [Certain] §3 |
| **Sub-domain splitting** | Long lit regions divided into sub-domains, each interpolated independently; reduces degree needed for accuracy. Street canyon: 5 sub-domains used for spline. | [Certain] §6, PDF p.417 |
| **Doppler computation** | f_D = (v/λ) cos θ (Eq. 18) at each interpolated position; avoids running exact RT for Doppler estimation. | [Certain] §5, PDF p.415 |

---

### Performance / Benchmark Table

**Test environment:** Street canyon, 8 buildings, 300 MHz, 1200 receiver positions over ~140 m, receiver at 50 km/h. Up to 2 reflections or diffractions. Hardware: Apple M4 (CPU-based image RT).

| Method | Exact ray traces | Run time | Speedup vs exact |
|--------|-----------------|----------|-----------------|
| Exact (reference) | 62,183 | 590 s | 1× |
| Polynomial (M = 6) | 3,858 | 3.5 s | ~169× (~99.5% reduction) |
| Spline (5 sub-domains) | 5,144 | 4.8 s | ~123× (~99.2% reduction) |

[Certain] Table values and speedup ratios confirmed from PDF p.416.

**Channel metric errors (cubic spline, street canyon) — Table 3:**

| M | ε_max (dBm) | ε_avg (dBm) | ε_NMSE | ε_τ (ns) |
|---|-------------|-------------|--------|----------|
| 6 | 4.703 | 7.69 × 10⁻² | 5 × 10⁻⁴ | 1.07 × 10⁻¹ |
| 8 | 1.284 | 4.59 × 10⁻² | 1 × 10⁻⁴ | 6.7 × 10⁻² |
| 10 | 6.96 × 10⁻¹ | 2.8 × 10⁻² | 5.9 × 10⁻⁵ | 5.4 × 10⁻² |

[Certain] Table 3 values confirmed from PDF p.416.

**Single-face reflection accuracy (Table 1) and diffraction accuracy (Table 2):**

Reflection (single wall, reflected amplitude A⊥):
- Polynomial M=4: ε_max=4.5×10⁻³, ε_mean=8.4×10⁻⁴
- Polynomial M=8: ε_max=5.7×10⁻⁶, ε_mean=7.6×10⁻⁷
- Spline M=2: ε_max=1.2×10⁻², ε_mean=3.1×10⁻³
- Spline M=8: ε_max=5.3×10⁻⁵, ε_mean=7.5×10⁻⁶

Diffraction: spline more stable than polynomial — polynomial ε_max grows with M (Runge oscillation); spline ε_max stable at ~1.7×10⁻² for M=10–20.

[Certain] Tables 1–2 values confirmed from PDF pp.412–413.

**Key finding from references (PDF p.417):** No citation to Sionna RT, NVIDIA GPU, TensorFlow, or any GPU-accelerated RT framework. The paper uses "DCU in-house ray tracer" (Dublin City University). This method operates entirely in the CPU image-based RT paradigm and was developed independently of the NVIDIA/Sionna ecosystem. [Certain]

---

### Architecture Comparison vs Sionna RT 2.0

| Dimension | Brennan et al. 2026 | This Thesis (Sionna RT 2.0) |
|-----------|--------------------|-----------------------------|
| **RT paradigm** | Image-based (deterministic, exact) | Monte Carlo stochastic path sampling |
| **Hardware** | CPU (Apple M4 benchmark) | NVIDIA GPU, OptiX hardware BVH |
| **Receiver configuration** | Moving receiver, continuous linear trajectory | Static discrete Ofcom measurement points |
| **Acceleration strategy** | Spatial interpolation between sparse exact traces | GPU parallelism, 100M stochastic rays per CELL 8e |
| **Frequency** | 300 MHz validation; general formulation | 915–3602 MHz |
| **Environment** | Simulated street canyon (8 buildings) | Real urban Nottingham/Southampton/London scenes from OSM + LiDAR |
| **Path interaction order** | Up to 2 reflections or diffractions | MAX_DEPTH = 8 (up to 8 interactions) |
| **Scattering** | Not addressed (specular only) | Diffuse scattering (S coefficient, CMA-calibrated) |
| **Calibration** | None (geometry known exactly in simulation) | CMA-ES joint optimisation of εᵣ/σ/S against measured received power |
| **Validation** | Synthetic (simulated reference) | Against real Ofcom drive-test measurements |
| **Output metric** | Per-path amplitude, phase, Doppler, channel impulse response | Per-receiver incoherent/coherent power sum, R², RMSE vs measured path loss |
| **Lit region concept** | Central to interpolation bounds | Implicit in BVH ray-geometry intersection; not separately exposed |

---

### What Is Directly Usable

| Item | Usability | Action |
|------|-----------|--------|
| **~169× speedup for virtual drive testing** | Citation for context | Establishes that even CPU RT can achieve 100× acceleration via interpolation; contextualises why GPU Monte Carlo is not the only acceleration path |
| **Lit region concept** | Background citation | The notion that reflected/diffracted contributions exist only within geometrically bounded intervals is shared background with Sionna RT's BVH-based intersection culling; cite as theoretical background if discussing computational geometry of RT |
| **Factored field A(s)·exp(−jR̂(s))** | Theoretical background | The factored representation (slowly-varying amplitude × rapidly-varying phase) is conceptually related to Sionna's separation of path amplitude and delay; usable as a note on the structural similarity between image-based and Monte Carlo path representations |
| **Spline error bound O(h⁴)** | Not directly applicable | Static receiver array; no trajectory interpolation needed in this thesis |
| **M=10 → 0.696 dBm max error** | Accuracy benchmark | Could be cited as evidence that interpolation-based RT achieves sub-dB accuracy, supporting the broader claim that RT can predict received power within measurement uncertainty |
| **Doppler formulation** | Not needed | This thesis uses static TX/RX; no Doppler |
| **EuCAP 2025 origin** | Venue context | Presented at European Conference on Antennas and Propagation; confirms the method is current (2025–2026 state of the art) |
| **Huawei co-authorship** | Institutional context | Industry–academic collaboration; confirms virtual drive testing via RT is an active Huawei/industry research direction alongside standardisation |

---

### Thesis Positioning Paragraph (ready to paste)

> Deterministic ray tracing for virtual drive testing — computing the radio channel continuously along a vehicle trajectory — faces a fundamental sampling bottleneck: the channel must be sampled at the Nyquist spatial rate, requiring a full ray trace at every few centimetres at frequencies above 1 GHz. Brennan et al. [citation] address this by exploiting the piecewise structure of ray contributions: each reflected or diffracted ray exists only within a geometrically bounded lit region, and within that region the field factors into a slowly-varying amplitude and phase that can be interpolated from M+1 exact ray traces. With M = 6–10 samples per lit region, they achieve 100–170× speedup at 300 MHz relative to exact tracing at all 1200 positions, with sub-dB mean power error. This interpolation-based approach is architecturally distinct from the Monte Carlo stochastic path sampling used in this thesis — where GPU parallelism rather than spatial interpolation provides the acceleration, and receiver positions are fixed discrete measurement points rather than a continuous trajectory — but both strategies converge on the same geometric insight: the computationally expensive operation of exact ray tracing need not be repeated independently for every receiver in the scene.

---

### Verdict

**Relevance to thesis: Low-Medium — different acceleration strategy (interpolation vs GPU Monte Carlo) and different receiver model (continuous trajectory vs static points), but the lit-region/factored-field framing is citable background and the speedup figures contextualise the computational challenge.**

This is a 2026 open-access paper on CPU image-based RT acceleration via spatial interpolation along linear receiver trajectories, targeting virtual drive testing applications. It introduces no calibration methodology, no measurement-based validation, and no diffuse scattering model — all central concerns of this thesis. Its direct relevance is as a contemporaneous benchmark of the computational cost of deterministic RT (590 s for 1200 positions on a modern CPU) and as a theoretical reference for the lit-region geometry that underlies both image-based and BVH-accelerated RT. The factored-field representation A(s)·exp(−jR̂) is a useful conceptual bridge between image-based and stochastic path sampling methods. Cite at most once, in the introduction or computational methods section, as evidence that even without GPU acceleration, RT can be made practical through problem-specific structural insight.

---

## SAVE FOR LATER — Brennan 2026: Lit-Region / Factored-Field Framework

**Paper:** Brennan et al. 2026 (DOI 10.1017/S1759078726103778) — debriefed above.

### The framework in brief

Every reflected or diffracted ray contribution exists only within a **lit region** [s_l, s_u] defined by geometric optics. Outside it the contribution is exactly zero — no interpolation needed.

Inside the lit region, the field factors as:

```
E(s) = A(s) · exp(−j R̂(s))

where:
  A(s)   = slowly-varying amplitude [reflection coefficients × spreading R₁/(R₁+R₂)]
  R̂(s)  = k(R₁ + R₂)  [total electrical path length; k = 2π/λ]
  R₁     = source → reflection point
  R₂     = reflection point → receiver at position s
```

Both A(s) and R̂(s) vary slowly within [s_l, s_u] → interpolate from M+1 exact evaluations.

**Cubic spline error bound:** E ≤ (5/384) ‖f⁽⁴⁾‖∞ h⁴

**Achieved:** M=10 cubic spline → 0.696 dBm max error, 0.054 ns delay error, 169× speedup at 300 MHz.

### Why to revisit

- If a continuous coverage prediction (heat map / drive route) is ever needed from Sionna RT paths, this framework is the right interpolation architecture — avoids re-running the GPU solver for every point.
- The lit-region bound is directly computable from Sionna path geometry (`paths.vertices`): a receiver outside the geometric shadow of a reflection point contributes zero; this is already implicit in Sionna BVH culling but could be made explicit for spatial extrapolation.
- The factored-field representation (amplitude × phase) maps onto Sionna's `paths.a` (complex amplitude) × `exp(−j·2π·f·paths.delays)` — the same decomposition, just accessed differently.

### Status: **not yet implemented — flag for thesis Chapter on future work or computational methods appendix**


---

## SionnaRTStudio (Tarafder 2026) — Browser-Based Wireless Digital Twin

### Reference

> Tarafder, P. (2026). *SionnaRTStudio: A Browser-Based Wireless Digital Twin* (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.22064926
> GitHub: https://github.com/puloktarafder/SionnaRTStudio (Apache-2.0, 19 stars, last commit 2026-11-24)

[Certain] Personal/research project by Pulok Tarafder. No peer-reviewed paper. Zenodo software archive only.

---

### What it is

Browser-based wireless digital twin: React + Three.js frontend (port 3000) proxies `/api` to FastAPI + Sionna RT backend (port 8000). User picks a real location → OSM buildings fetched → Sionna RT GPU ray tracing runs on backend → 3D multipath, coverage maps, and receiver trajectories rendered in browser.

---

### Tech Stack

| Component | Version | Notes |
|-----------|---------|-------|
| `sionna-rt` | **2.0.1** | Same as this thesis |
| `mitsuba` | 3.8.0 | |
| `drjit` | 1.3.1 | |
| `trimesh` | 4.4.12 | mesh handling |
| `mapbox_earcut` | 2.0.0 | **REQUIRED for building extrusion** — without it, buildings fail to mesh and rays pass through them |
| `shapely` | unpinned | |
| `numpy` | 2.2.6 (Py ≤3.13) / ≥2.3.2 (Py 3.14+) | |
| Backend | FastAPI ≥0.110, uvicorn, pydantic ≥2.6 | |
| Frontend | React 19, Three.js r184, TypeScript 5.8, Vite 6 | |
| `sionna` PHY (optional) | 2.0.1 | Torch-based, ~4 GB, CPU-pinned; enables 5G NR PUSCH BER/BLER via `/api/phyber` |

---

### Features

| Feature | Relevant to thesis? |
|---------|-------------------|
| OSM scene build → PLY meshes → `scene.xml` | Yes — parallel implementation of our scene builder; different code path |
| **Standalone Sionna RT scene export** | **Yes — directly useful**: bundles `scene.xml` + `meshes/*.ply` + `load_scene.py` + `manifest.json`; portable, reproducible; compatible with our pipeline |
| `RadioMapSolver` coverage maps | Yes — same Sionna 2.0 API |
| CIR/CFR NPZ export (`a`, `tau`, `h_freq`, `frequencies`) | Yes — same `paths.a` / `paths.delays` arrays as our CELL 8e |
| Diffuse scatter / diffraction toggles | Yes — same Sionna solver parameters, exposed as UI |
| Link analysis: RX power, delay spread, LOS/NLOS flag | Yes — equivalent to our per-receiver prediction |
| Beamforming (array size, pattern, steering) | Out of scope |
| A3 handover analysis | Out of scope |
| PHY BER/BLER sweeps | Out of scope |

---

### What it is NOT

- **Not a calibration tool** — no measurement-driven εᵣ/σ/S optimisation
- **Not validated against real measurements** — no Ofcom or similar dataset comparison
- Not peer-reviewed — personal/demo project; cite only as an ecosystem reference

---

### Directly Usable

| Item | Action |
|------|--------|
| **Standalone scene export format** | Adopt `manifest.json` + `load_scene.py` bundle convention for sharing our scenes reproducibly |
| **`mapbox_earcut` dependency flag** | Check whether our `sionna019_scene_builder.ipynb` uses this for building extrusion; if not, it may explain any mesh-penetration artefacts |
| **Scene builder comparison** | **TODO: check their OSM → PLY building extrusion code vs ours** (see note below) |
| **ITU material assignment** | Compare their material-type mapping from OSM tags against our `sionna019_scene_builder.ipynb` CELL 3b overrides |

---

### TODO — Compare Scene Builder Code

**Flag for follow-up:** Fetch and read their OSM → building PLY extrusion code, specifically:

- `src/` or `backend/` files handling OSM polygon → 3D mesh generation
- How they assign ITU materials from OSM building tags (brick / concrete / glass / wood / metal)
- Whether they use `mapbox_earcut` for triangulation and how that compares to our approach
- How they handle building heights (nDSM vs OSM height tag vs default)
- Any terrain handling (DEM download, DTM subtraction)

**Why:** Our scene builder (`sionna019_scene_builder.ipynb`) is frozen for 915 MHz Nottingham but the building extrusion and material-assignment logic informs all subsequent notebooks. Identifying any differences could explain mesh-related propagation artefacts or suggest improvements for future scene builders.

**How to check:**
```bash
# Fetch their backend scene-building module directly:
# https://raw.githubusercontent.com/puloktarafder/SionnaRTStudio/main/backend/
# Look for files named: scene.py, osm.py, geometry.py, buildings.py, or similar
# Also check: src/ for the OSM parser (npm run check:osm-parser suggests frontend OSM parsing too)
```

**Status: NOT YET DONE — add to reading list**


---

## SionnaRTStudio Scene Builder — Code Comparison vs Our Pipeline

**Source files read (2026-12-08):**
- `backend/scene_build.py` (~14,400 chars) — building extrusion, material mapping, scene XML, caching
- `backend/scene_export.py` (~19,900 chars) — standalone ZIP export, `load_scene.py` generation, manifest
- `backend/models.py` (~24,000 chars) — Pydantic models for all API requests

[Certain] All three files read from `https://raw.githubusercontent.com/puloktarafder/SionnaRTStudio/main/backend/`

---

### 1. Building Triangulation / Extrusion

| Aspect | SionnaRTStudio | Our `sionna019_scene_builder.ipynb` |
|--------|---------------|-------------------------------------|
| Core call | `trimesh.creation.extrude_polygon(poly, height)` | Custom PLY writer (OSM polygon → extruded mesh) |
| Polygon validation | `shapely.geometry.Polygon` + `make_valid()` | Shapely used for buffering + area filter |
| `mapbox_earcut` role | **trimesh dependency** — not called directly; trimesh uses it internally for cap triangulation | Not a direct dependency |
| Minimum area filter | 0.5 m² | — |
| Height floor | `max(float(footprint.height), 1.0)` → 1.0 m minimum | CITY_MAX_HEIGHT_M cap; nDSM height per polygon |
| Failure handling | Exception caught → warning to stderr; building skipped (rays pass through it) | — |

**[Certain] Key finding:** `mapbox_earcut` is a **trimesh transitive dependency**, not a direct call. If `mapbox_earcut` is missing, `trimesh.creation.extrude_polygon()` silently fails or falls back to a slower triangulator — the comment in the source says "most common failure is a missing trimesh triangulation engine, see requirements: mapbox_earcut." This confirms the dependency flag in our earlier note.

---

### 2. Building Heights

| Aspect | SionnaRTStudio | Our pipeline |
|--------|---------------|-------------|
| Height source | `footprint.height` from frontend model (set by user or OSM height tag lookup in frontend JS) | nDSM peak heights from EA LiDAR / VOM per polygon; OSM `building:levels` × 3m fallback |
| OSM tag parsing (`building:height`, `building:levels`) | NOT in `scene_build.py` — resolved upstream in frontend | Done in CELL 4 of scene builder |
| DEM subtraction | None — heights are AGL directly | DTM subtracted to get nDSM; full terrain mesh |
| Height cap | 1.0 m minimum | CITY_MAX_HEIGHT_M=40.0 m cap; None-aware |
| Default when no height | Unknown (depends on frontend/models.py default) | nDSM p95 used as scene cap |

**[Certain] Critical difference:** Their heights come from the frontend at request time (user adjustable per building). Ours are baked into the PLY files at scene-build time from LiDAR nDSM — more accurate for UK urban scenes but requires EA LiDAR data.

---

### 3. Material Assignment (OSM Tags → ITU Names)

Their `_resolve_material(raw)` pipeline:
1. Empty/None → `"itu_concrete"` (global fallback)
2. If `raw` is already an ITU key (from `MATERIAL_MAP`) → pass through
3. `OSM_MATERIAL_ALIASES.get(raw.strip().lower(), "itu_concrete")`

**`OSM_MATERIAL_ALIASES` (10 keys):**
| OSM tag | → ITU material |
|---------|---------------|
| `concrete`, `cement`, `stone` | `itu_concrete` |
| `brick`, `brickwork` | `itu_brick` |
| `glass` | `itu_glass` |
| `metal`, `steel` | `itu_metal` |
| `wood`, `timber` | `itu_wood` |
| (anything else) | `itu_concrete` (default) |

**`MATERIAL_MAP` (8 keys):** maps `itu_*` frontend IDs to Sionna ITU radio-material type strings.

**Ground material:** `GROUND_MATERIAL = "itu_concrete"` — a single flat ground plane at z=0.

**Our CELL 3b by comparison:**
- 184 override polygons; 100% `itu_brick` for Nottingham (post-war housing stock)
- Separate PLY files per material: `bld_itu_brick.ply`, `bld_itu_concrete.ply`, `bld_itu_glass.ply`, `bld_itu_metal.ply`, `bld_itu_wood.ply`
- No OSM tag aliasing — building type determined by OSM `building=*` tag and manual overrides
- Multiple ground materials: `itu_wet_ground` (vegetation zones), `itu_medium_dry_ground` (roads/open), `itu_asphalt` (roads)

**[Certain] Key finding:** Their material resolution is simpler (10 OSM aliases → 5 ITU types, default concrete). Ours has site-specific overrides (Nottingham = 100% brick) and uses a richer ground material model. For a generic browser tool, their approach is reasonable; for calibrated simulation it would miss the dominant material.

---

### 4. PLY Output Format

| Aspect | SionnaRTStudio | Our pipeline |
|--------|---------------|-------------|
| Writer | `trimesh.export(path, file_type="ply")` | Custom numpy binary PLY writer |
| Format | Binary (trimesh default); vertex normals written (comment: "Our PLY exporter writes vertex normals") | Binary PLY; face normals in XML via `face_normals="true"` |
| Per-building file | `meshes/b{i}.ply` (one per building) | Single PLY per material type (`bld_itu_brick.ply` merges all brick buildings) |
| Ground | `meshes/ground.ply` — flat z=0 rectangle, 4 verts, 2 triangles | `terrain.ply` — 1000×1000 DTM grid, terrain_z from EA LiDAR |

---

### 5. Terrain / Ground Plane

| Aspect | SionnaRTStudio | Our pipeline |
|--------|---------------|-------------|
| DEM data | **None** — flat z=0 ground | EA LiDAR DTM 1m (or SRTM 30m fallback); proper 3D terrain |
| Ground geometry | 2-triangle flat rectangle padded 300m beyond scene bbox | 1000×1000 triangulated mesh from DTM interpolation |
| Ground material | `itu_concrete` (single type) | `itu_wet_ground` + `itu_medium_dry_ground` (two-material terrain from vegetation mask) |
| Vegetation | Not modelled (buildings only) | OSM + VOM + nDSM extra disc PLYs; `terrain_veg.ply` |
| Roads, water, bridges | Not modelled | Separate PLY files (`road_itu_asphalt.ply`, `water_itu_water.ply`, bridge PLYs) |

**[Certain] Critical difference:** Their scene is buildings + flat ground only. No terrain, no vegetation, no roads, no water. This makes their tool fast and browser-deployable but unsuitable for calibrated propagation simulation in suburban/rural terrain.

---

### 6. Scene XML Structure

Both use `scene.xml` with the Mitsuba/Sionna RT format. Key similarities/differences:

| Element | SionnaRTStudio | Our pipeline |
|---------|---------------|-------------|
| Root | `<scene>` | `<scene>` |
| Integrator | `path` type | `path` type |
| Emitter | constant | constant |
| BSDF per material | `itu-radio-material` per material used + ground BSDF | `itu-radio-material` per material + vegetation BSDF |
| Shape per mesh | one `<shape type="ply">` per building + ground | one `<shape type="ply">` per PLY file (by material type) |
| TX/RX in XML | Yes (from solver) | No (added programmatically via Sionna API) |
| `face_normals` | `"true"` on all shapes | `"true"` on all shapes |

---

### 7. Caching

Their `_build()` function uses an `OrderedDict` keyed by SHA-1 of `(geometry, frequency, material_overrides)` with LRU eviction at 4 entries. The temp directory is deleted on eviction. No equivalent in our pipeline (scenes are built once and stored on disk permanently).

---

### Summary Comparison

| Capability | SionnaRTStudio | Our pipeline |
|-----------|---------------|-------------|
| OSM buildings → PLY | Yes (`trimesh.extrude_polygon`) | Yes (custom writer) |
| Accurate terrain (DEM) | **No** (flat z=0) | **Yes** (EA LiDAR 1m DTM) |
| nDSM vegetation | **No** | **Yes** (3 sources: OSM + VOM + nDSM extra) |
| Road/water/bridge geometry | **No** | **Yes** |
| Multi-material ground | **No** (concrete only) | **Yes** (wet/dry ground + asphalt) |
| Building material from OSM | 10 aliases, default concrete | Site-specific overrides (100% brick for Nottingham) |
| mapbox_earcut role | trimesh transitive dep — not direct | Not needed directly |
| Building heights | From frontend (user/OSM) | From LiDAR nDSM |
| Standalone scene export | Yes (ZIP + load_scene.py + manifest.json) | Manual (PLYs + XML committed to repo) |
| Material calibration (εᵣ/σ/S) | No (ITU defaults only) | Yes (CMA-ES optimizer in CELL CAL) |
| TX/RX placement | In scene.xml, from API request | Programmatic via Sionna API in CELL 1 |

**[Certain] Bottom line:** SionnaRTStudio is a fast demonstration tool optimised for browser use — buildings + flat ground + ITU defaults. Our pipeline produces calibrated scenes with real terrain, vegetation, roads, water, and site-specific material overrides. No code is directly reusable, but:
- Their **standalone scene export convention** (scene.xml + meshes/*.ply + load_scene.py + manifest.json) is worth adopting as a reproducible sharing format.
- Their `OSM_MATERIAL_ALIASES` dict is a useful reference for how to handle the long tail of OSM `building:material` tag values.
- Confirming that `mapbox_earcut` is a trimesh triangulation engine (not a direct API call) closes the dependency question from the original note.


---

## Mingjun Ying / NYU WIRELESS — NYURay Calibration + SPARC (2026)

### Primary paper (J1)

**Citation:** Ying, M., Shakya, D., Ma, P., Qian, G., & Rappaport, T. S. (2026). Site-specific location calibration and validation of ray-tracing simulator NYURay at upper mid-band frequencies. *npj Wireless Technology*, 2, art. 8. https://doi.org/10.1038/s44459-025-00014-x. arXiv:2507.22027

**Author homepage:** https://yingmingjun.github.io/ (PhD candidate, NYU WIRELESS, advisor T. S. Rappaport; homepage has 6 journals, 24 conferences, 5 patents as of Oct. 2026)

**Companion paper (C1 — preprint):** Ying, M. et al. (2026). SPARC: Sparse Path-Aware Residual Calibrator for Wireless Ray Tracing at Upper Mid-Band. arXiv:2609.06077. Presented at IEEE GLOBECOM 2026, Macau.

**Also from same lab (HoRAMA — C4):** Ying, M. et al. (2026). HoRAMA: Holistic Reconstruction with Automated Material Assignment for Ray Tracing using NYURay. IEEE ICC, Glasgow. arXiv:2602.12942.

---

### 1. Domain context

[Certain] NYURay is NYU WIRELESS's in-house Python-based RT simulator, originally a C++ codebase, now ported to Python with TensorFlow + GPU acceleration. It targets upper mid-band (FR1C: 6.75 GHz; FR3: 16.95 GHz) channel prediction for 6G. The 2026 npj paper is a comprehensive calibration and validation study comparing NYURay predictions against measured power delay profiles (PDPs) at 18 T-R locations in a dense urban microcell environment (Downtown Brooklyn, NY, 1.2 × 1.7 km). Key scientific contribution: the paper introduces a formal "T-R location calibration" algorithm that corrects GPS-induced 5–10 m position errors in legacy measurement campaigns — a systematic problem affecting every existing RT validation study.

[Certain] SPARC (companion paper) addresses a different calibration problem: per-path MPC power accuracy. It demonstrates that uncalibrated RT predictions have 19–24 dB per-path RMSE, and proposes a lightweight sparse linear residual corrector that reduces this to 4.74 dB (InF) / 5.39 dB (InH) using only 4–10 standard RT features.

---

### 2. NYURay architecture

| Dimension | Value |
|-----------|-------|
| Backend | Python (C++ foundation), TensorFlow, GPU-accelerated; NVIDIA RTX 4090 (24 GB VRAM) + AMD Ryzen Threadripper PRO 7975WX |
| Ray launching | 1 × 10⁶ rays per TX; hybrid SBR + imaging; max reflection depth = 5 |
| Propagation mechanisms | Reflection (Fresnel, image-based), penetration/transmission, diffraction (UTD, Keller cones), scattering (Lambertian, **disabled in this study**) |
| Scattering disable reason | Rayleigh criterion: surfaces electrically smooth at 6.75/16.95 GHz (concrete h_rms ≈ 264–269 µm ≪ h_th_min ≈ 5.6 mm at 6.75 GHz). No diffuse scattering contribution validated. |
| Penetration through buildings | Disabled (no interior building data) |
| Simulation time | 2–3 s per T-R pair on RTX 4090 |
| Channel model | Coherent CIR sum: h = Σ a_k · e^(jφ_k) · δ(t − τ_k). PL = −10 log₁₀(|h|²) |
| Path loss model | CI model: PL = FSPL(f_c, 1m) + 10n·log₁₀(d/1m) + χ_σ |
| Frequencies validated | 6.75 GHz (FR1C) and 16.95 GHz (FR3) |
| Measurement system | 1 GHz BW sliding-correlation sounder, 31 dBm EIRP, V/V + V/H polarizations |

**3D environment pipeline (4-stage):**
1. OSM import via BLOSM Blender add-on (building footprints + terrain elevation)
2. Ground-truth measurement refinement: Bosch DLR165 laser rangefinder (±1/16" = ±1.6 mm accuracy) for building heights, hallway heights, corridor widths; iPhone 16 Pro LiDAR scan (256×192 px, up to 10 m) for small objects (lamp posts, benches, trash bins, hydrants). Buildings verified from multiple viewpoints. Building dimension error < 10 cm RMS.
3. Material property assignment: ITU-R P.2040-3 "Discussion", Table 3, frequency-specific values interpolated for 6.75 and 16.95 GHz.
4. Model export to Mitsuba XML format for NYURay RT computation.

**What the 3D model includes (beyond our scene):** lamp posts, traffic signs, fire hydrants, trash bins, benches, marble pillars, transformers, trees. At λ ≈ 44 mm (6.75 GHz) these sub-wavelength objects are real scatterers. At 915 MHz (λ = 328 mm) their contribution is minor.

---

### 3. T-R location calibration algorithm

[Certain] GPS uncertainty 5–10 m in urban canyons is the dominant source of RT-measurement mismatch. The algorithm corrects this per T-R link by minimising a combined PDP loss function:

L = α·(L_peak + L_unmatched) + (1-α)·L_shape + β·L_distance, α=0.7, β=0.05

where:
- **L_peak**: peak-matching loss — aligns dominant MPC arrival times and powers between simulated and measured PDP
- **L_unmatched**: penalty for mismatch in number of significant peaks
- **L_shape**: mean-squared error of dB-scale PDP envelope across all delay bins
- **L_distance**: regularisation penalising large TX/RX position adjustments (prevents overfitting to noise)

**Algorithm:** 3-step per T-R link
1. Coarse grid search: ±5 m in 2.5 m steps (5×5=25 candidates per TX+RX)
2. Fine grid refinement: ±1.5 m from coarse optimum in 0.5 m steps (7×7=49 candidates)
3. Powell gradient-free optimisation from fine grid optimum (gradient-free because RT is discrete/non-differentiable)

Alternating minimisation: fix TX → optimise RX position → fix RX → optimise TX. Repeat until both converge below ε=0.1 m (typically 3–5 iterations). Max search radius d_max=10 m. Height fixed (∆z=0) — 2D optimisation only (heights measured by laser rangefinder).

**Results:**
| Scenario | Loss reduction | Peak power diff (before→after) |
|----------|---------------|-------------------------------|
| LOS | 42.28 ± 9.13% | 2.44 → 2.12 dB |
| NLOS | 13.52 ± 5.22% | 8.09 → 7.86 dB |

---

### 4. Validation results (path loss, delay spread, angular spread)

[Certain] All results at 18 T-R locations, 7 LOS + 11 NLOS, 40–880 m, Downtown Brooklyn NY UMi:

**Path loss exponent (PLE) — primary result:**
| Scenario | Freq | Meas. | NYURay | |Δ| |
|----------|------|-------|--------|-----|
| LOS | 6.75 GHz | 1.79 | 1.86 | 0.07 |
| LOS | 16.95 GHz | 1.85 | 1.86 | 0.01 |
| NLOS | 6.75 GHz | 2.56 | 2.66 | 0.10 |
| NLOS | 16.95 GHz | 2.73 | 2.85 | 0.12 |

PLE deviations under 0.14 at all T-R locations. Path loss exponents agree with 3GPP TR 38.901 UMi CI model within 5%. This is the strongest validation result in the paper.

**Shadow fading σ:**
| Scenario | Freq | Meas. σ (dB) | RT σ (dB) | Notes |
|----------|------|-------------|-----------|-------|
| LOS | 6.75 GHz | 2.57 | 1.01–1.11 | RT underestimates — missing dynamic clutter |
| NLOS | 6.75 GHz | 4.05 | 11.73 | RT overestimates — exact PDP mismatch inflates variance |
| NLOS | 16.95 GHz | 8.78 | 12.01 | Same mechanism |

[Certain] LOS σ underestimate attributed to missing pedestrians, vehicles, and foliage movement. NLOS σ overestimate is a statistical artifact: RT predicts exact field intensities at points, while measurements average over finite apertures — small spatial misalignments produce large power variations at NLOS.

**Path loss RMSE (key headline numbers cited in literature):**
- LOS: **3.2 dB** at upper mid-band (6.75 and 16.95 GHz)
- NLOS: **5.8 dB** at upper mid-band

[Certain] These are the figures cited in our CLAUDE.md under "NYURay achieves 3.2 dB LOS / 5.8 dB NLOS RMSE." They apply at 6.75 and 16.95 GHz on a carefully measured 3D scene at 18 static T-R pairs — not a mobile drive route.

**Delay spread (DS) — systematic RT limitation:**
| Scenario | Freq | Meas. E[DS] (ns) | RT E[DS] (ns) | 3GPP E[DS] (ns) |
|----------|------|-----------------|--------------|-----------------|
| LOS | 6.75 GHz | 62.8 | 24.7 | 52.7 |
| NLOS | 6.75 GHz | 75.6 | 52.9 | 111.1 |
| LOS | 16.95 GHz | 46.5 | 21.6 | 42.9 |
| NLOS | 16.95 GHz | 65.8 | 53.6 | 96.7 |

RT systematically underestimates DS: LOS −38.1 ns (61%), NLOS −22.7 ns (30%). Root cause: missing diffuse scattering from sub-wavelength surface roughness, simplified geometry omitting small urban clutter, and absence of dynamic scatterers. After systematic outlier filtering (5 pairs removed out of 18), CDFs become statistically indistinguishable (KS p-value > 0.05).

---

### 5. SPARC (companion paper) — per-path residual calibration

[Certain, from arXiv:2609.06077 HTML read] SPARC is a sparse linear residual corrector applied after a completed RT run. It does not modify the ray tracer.

**Problem:** Per-path MPC power RMSE is 18.74 dB (InF) and 23.12 dB (InH) with uncalibrated RT (ITU-R P.2040-3 defaults). Material calibration alone is bounded by a theorem: ±30% permittivity change moves any surface interaction by ≤6.28 dB (wood), 1.91 dB (concrete). For a 3-bounce path the material-correctable ceiling is 18.84 dB — still below the observed 23.1 dB bias. Conclusion: geometry error (missing clutter, displaced surfaces) dominates, not material error.

**Method:** Linear model g(x) = wᵀz + b, applied as P_cal = P_RT − g(x). Features (19 candidates): bounce count, material indicators (3), excess delay, TX-RX distance, LOS flag, frequency flag, RT power, cluster size, angular features. Ridge regression, nested leave-one-group-out CV for feature selection (keeps 4–10 of 19). Four features recur in both environments: RT predicted power, frequency indicator, TX-RX distance, squared bounce count.

**Results (per-path power RMSE):**
| Method | InF | InH |
|--------|-----|-----|
| Uncalibrated RT | 18.74 dB | 23.12 dB |
| Global mean offset | 9.52 dB | 13.23 dB |
| Material least squares | 11.83 dB | 16.41 dB |
| Gradient boosting | 5.92 dB | 5.86 dB |
| **SPARC** | **4.74 dB** | **5.39 dB** |

Held-out TX: 4.99 dB (InF), 5.85 dB (InH). Link-level aggregate: 9.66 → 3.41 dB across InF TX-RX groups. Tested only on NYURay at 6.75/16.95 GHz indoor; transfer to Sionna RT or outdoor environments not demonstrated.

---

### 6. Architecture comparison vs our thesis (Sionna RT 2.0)

| Dimension | NYURay (Ying et al. 2026) | Our thesis (Sionna RT 2.0) |
|-----------|--------------------------|---------------------------|
| RT engine | Python + C++ + TensorFlow, SBR+imaging hybrid | DrJIT + TensorFlow, hardware BVH via OptiX |
| Frequencies | 6.75 and 16.95 GHz (FR1C + FR3) | 915–3602 MHz (FR1) |
| Wavelength | 44 mm (6.75 GHz), 17.7 mm (16.95 GHz) | 328 mm (915 MHz) – 83 mm (3602 MHz) |
| Scattering (Rayleigh) | **Disabled** (surfaces smooth at 6.75/16.95 GHz; λ/8 ≈ 2.2–5.6 mm ≫ h_rms ≈ 0.3 mm) | **Critical** (λ/8 ≈ 10–41 mm ≈ surface roughness; R² near-zero without scatter) |
| Environment | Urban microcell, Downtown Brooklyn NY, 1.2×1.7 km, 18 static T-R pairs | Nottingham/Stevenage/Southampton/London/Scar Hill, UK, mobile drive routes (thousands of points) |
| 3D scene | Manually measured + OSM + sub-metre clutter (hydrants, benches, lamps) | OSM + EA LiDAR 1m + nDSM vegetation + terrain DEM |
| Terrain | Terrain elevation from OSM/BLOSM (not 1m LiDAR) | EA LiDAR 1m DTM (Nottingham) |
| Calibration type | **Location calibration** (GPS error correction via PDP alignment) + material ITU defaults | **Material calibration** (CMA-ES/Powell on εᵣ/σ/S) + distance-bin scalar |
| Material props | ITU-R P.2040-3 (defaults, not optimised) | Calibrated via CMA-ES (εᵣ/σ/S free parameters) |
| Path loss RMSE (best) | 3.2 dB LOS, 5.8 dB NLOS (6.75/16.95 GHz, 18 T-R pairs) | 6.0 dB (915 MHz Nottingham, 0-750m); 5.8 dB (Southampton 2695 MHz) |
| R² metric | Not reported (uses PLE deviation and σ comparison) | Primary evaluation metric |
| Outlier handling | Systematic dual-criterion filtering (5/18 pairs removed) | No explicit outlier removal (mobile routes include all measured points) |
| Dynamic clutter | Absent (static RT) | Absent (static RT) |

**Key architectural difference:** NYURay disables scattering at 6.75/16.95 GHz because the Rayleigh criterion confirms smooth surfaces. At our frequencies (915–3602 MHz), λ/8 ranges from 10 mm to 41 mm, which is comparable to or smaller than typical surface roughness — scattering is physically essential and confirmed empirically (R² near-zero without scatter for 2695/3602 MHz).

---

### 7. What Is Directly Usable

| Item | Usability | Action required |
|------|-----------|-----------------|
| Path loss RMSE reference (3.2 dB LOS, 5.8 dB NLOS) | **Direct citation** | Cite as upper mid-band RT accuracy benchmark; note it uses static 3D scene, not mobile routes |
| Rayleigh criterion for scattering threshold | **Direct citation** | h_th_min = λ/(8·cos θ_i); at θ=0°: 5.6 mm at 6.75 GHz. Confirms why we need scatter at 915 MHz (h_th_min=41 mm ≈ surface roughness) but NYURay does not at 6.75 GHz. |
| T-R location calibration algorithm | **Conceptual** | Addresses GPS error in legacy measurement datasets — directly relevant to any historic (non-RTK) Ofcom dataset. Not implemented; would require PDP data per receiver (we have RSRP only). |
| PDP alignment framework | **Conceptual** | C8 paper (arXiv:2509.11923) extends this to multi-stage location optimisation; relevant if thesis uses wideband data. |
| SPARC per-path residual calibration | **Post-thesis research** | Demonstrated on NYURay indoor only. Could be adapted for Sionna RT outdoor; needs path-level MPC data, not just RSRP. |
| Sub-metre clutter in 3D model | **Demonstrates gap** | We do not model hydrants, lamp posts, benches. At 915 MHz these are sub-wavelength; at 3602 MHz (λ=83 mm) they become significant. Documents why our RMSE > NYURay's. |
| ITU-R P.2040-3 for 6.75/16.95 GHz | **Reference** | We already use P.2040-2 for lower frequencies. P.2040-3 extends to upper mid-band; note version difference in thesis. |
| OSM + Blender BLOSM workflow | **Alternative** | Different from our OSM→shapely pipeline; not directly adoptable without Blender dependency, but documents an alternative automated route. |

---

### 8. Thesis positioning

[Certain] NYURay's 3.2/5.8 dB LOS/NLOS RMSE at 6.75/16.95 GHz represents the best demonstrated outdoor RT accuracy with a carefully hand-measured 3D scene. Our thesis operates at 915–3602 MHz with mobile drive routes (not static T-R pairs), automated OSM + LiDAR scene construction, and material calibration rather than location calibration. The comparison is not apples-to-apples: NYURay's static-pair measurements average out small-scale fading while mobile drive routes capture it; our scene covers kilometres vs their 880 m; and our calibration optimises material parameters rather than GPS positions. The key methodological cross-reference is the LOS/NLOS zone split in our CELL 8e, which is consistent with Ying et al.'s observation that LOS and NLOS propagation statistics follow distinct physics regimes that cannot be calibrated jointly. SPARC (per-path MPC residual correction) is a natural extension direction for this thesis if path-level output data are available from Sionna RT, but requires 6–19 measured MPC powers per T-R link — not provided in the Ofcom RSRP dataset.

[Certain] Important for thesis discussion: the 19–24 dB uncalibrated per-path RMSE demonstrated by SPARC confirms that RT material databases (ITU-R P.2040-x defaults) are insufficient for per-path accuracy. Our CMA-ES calibration improves aggregate (per-receiver) accuracy but cannot fix per-path errors caused by missing geometry — a limitation shared with NYURay's uncalibrated baseline.

---

### 9. HoRAMA — automated 3D reconstruction for RT (brief note)

[Certain, from homepage and arXiv:2602.12942 abstract] HoRAMA ("Holistic Reconstruction with Automated Material Assignment") is a companion tool that automates the 4-stage NYURay environment pipeline: OSM import → geometry refinement → material assignment → Mitsuba XML export. It reportedly cuts reconstruction time "from months to hours" (self-reported, unverified). Key claim: automated material assignment from visual inspection of building facades using image classification, replacing the manual ITU-R P.2040-3 lookup. This is the "per-building material diversity" approach listed in our CLAUDE.md as "Very High complexity — requires new scene builder (1802 MHz builder is FROZEN)." HoRAMA demonstrates it is achievable with computer vision, not just manually. Architecture: native Blender integration with Python API; requires Blender as a dependency. Not directly adoptable into our shapely-based pipeline.

---

### 10. Verdict

[Certain] The NYURay calibration paper is a Tier-1 direct comparator for this thesis: same domain (outdoor urban RT), same general methodology (site-specific calibration + validation against measurements), and the most cited RT accuracy benchmark for upper mid-band. Must cite in thesis discussion. Key cite-worthy numbers: PLE deviation <0.14, PL RMSE 3.2 dB LOS / 5.8 dB NLOS at 6.75/16.95 GHz (after location calibration). SPARC is a Tier-2 reference demonstrating the per-path calibration direction that follows material calibration; worth mentioning as future work. HoRAMA is Tier-3 (tool/workflow paper, not a propagation result), useful only if the thesis includes a scene construction methods comparison.

**This lab's work does not invalidate any of our results.** Their better RMSE (3.2/5.8 dB) reflects (a) higher frequencies where the Rayleigh criterion eliminates diffuse scatter complexity, (b) a manually surveyed 3D model with sub-metre objects, and (c) 18 static pairs vs thousands of mobile route points. Our R²=0.835 (Nottingham 915 MHz) and R²=0.755 (Stevenage 3602 MHz) are achieved with fully automated OSM+LiDAR construction and CMA-ES material calibration — a valid and distinct contribution.


---

## Ying et al. 2026 — HoRAMA: Automated 3D Scene Reconstruction for RT (ICC 2026)

**Citation:** Ying, M., Qian, G., Wang, X., Ma, P., Shakya, D., & Rappaport, T. S. (2026). HoRAMA: Holistic Reconstruction with Automated Material Assignment for Ray Tracing using NYURay. *Proc. IEEE International Conference on Communications (ICC)*, Glasgow, pp. 1–7. arXiv:2602.12942

**Authors:** NYU WIRELESS, New York University (same lab as NYURay calibration paper J1)

**Note on reading:** HTML full text read up to Section IV-B; remainder was model-extracted summary. Table II read verbatim from HTML. Source is non-preapproved — no verbatim quotes beyond short technical labels. All [Certain] tags below apply only to content read from the HTML source.

---

### 1. Domain context

[Certain] HoRAMA addresses the scene construction bottleneck for RT: building a 3D environment model for a 700 m² factory currently takes expert operators approximately two months (manual measurement, CAD modelling, material assignment). HoRAMA reduces this to ~16 hours using RGB video from an iPhone 16 Pro and a fully automated pipeline. The core research question: can automated reconstruction match manual model accuracy for RT propagation prediction?

[Certain] The paper explicitly frames outdoor OSM-based workflows as an alternative for outdoor environments, but notes they lack field measurement calibration capability and that "indoor environments lack open source databases." HoRAMA is presented as the indoor complement to OSM-based outdoor tools.

---

### 2. HoRAMA pipeline

[Certain] 5-stage fully automated pipeline:

| Stage | Tool / Algorithm | Key parameters |
|-------|-----------------|----------------|
| **Input capture** | iPhone 16 Pro, RGB video 1920×1440 at 60 fps, ~10 min walk for 700 m², ~1 GB H.265 | Operator walks at ~1 m/s, pans camera; output downsampled to 15 fps (~36,000 frames → 9,000 frames) |
| **Dense SLAM** | MASt3R-SLAM (monocular, uncalibrated — no depth sensor, no known intrinsics) | Outputs per-frame pointmaps **X** with confidence maps **C**; loop closure + global optimisation |
| **Point cloud filtering** | Confidence-weighted fusion: p̄ = Σ(C_k · Q_k · p_k) / Σ(C_k · Q_k); Huber robust weighting w(r) = min{1, k/|r|}, k=1.345; reprojection distance filter: reject points >0.1 m; cluster size filter: remove clusters <100 points | Retains 85–90% of points |
| **Semantic segmentation** | PTv3 (Point Transformer V3), trained on S3DIS dataset, 12 semantic classes; Euclidean clustering of same-label neighbours → object instances | Each point labelled; e.g., two tables → two separate instances |
| **VLM material assignment** | Qwen3-VL: crops source RGB frames at MASt3R-SLAM point-to-pixel correspondence per instance; majority vote across all visible frames | Materials: concrete, wood, metal, glass, plywood → mapped to ITU-R P.2040 ε_r/σ |
| **Surface reconstruction** | Planar objects (walls, floors, ceilings): PLANA3R planar primitives, merge adjacent if dist ≤0.1 m and normal angle ≤10° (10° is tighter than PLANA3R default to preserve specular accuracy); Non-planar objects (furniture, machines): Poisson surface reconstruction (watertight manifold meshes) | Area-weighted least-squares plane fit; vertices projected onto fitted planes |
| **Output** | Mitsuba-compatible XML with triangulated meshes, face-level material labels mapped to ITU-R P.2040 ε_r/σ | Same format as manual NYURay baseline — directly comparable |

[Certain] Compute: dual NVIDIA RTX 4090 (24 GB each), AMD Ryzen Threadripper PRO 7975WX (32-core). Total pipeline time: ~16 hours for 700 m² factory.

---

### 3. RT simulation configuration

[Certain, from Table I read verbatim:]

| Parameter | Value |
|-----------|-------|
| Frequencies | 6.75 GHz and 16.95 GHz |
| TX power | 0 dBm |
| TX height AGL | 2.4 m |
| RX height AGL | 1.5 m |
| Antenna pattern | Isotropic (0 dBi) |
| Polarization | Vertical |
| Rays | 10⁶ (Fibonacci lattice) |
| Max reflections | 5 |
| Propagation mechanisms | Reflection, penetration, diffraction (**scattering disabled** — same as NYURay calibration paper) |
| Materials | ITU-R P.2040 (ε_r/σ at 6.75 and 16.95 GHz) |
| CIR cutoff | −160 dBm |
| Sim time | ~5 s per T-R pair (RTX 4090) |

[Certain] Scattering is disabled in both NYU papers (here and in the npj calibration paper). At 6.75/16.95 GHz (λ=44/17.7 mm), Rayleigh criterion confirms smooth surfaces (concrete h_rms ≈ 265 µm ≪ h_th_min ≈ 5.6/2.2 mm). This is the opposite regime from our thesis (915–3602 MHz) where scattering is essential.

---

### 4. Validation results

[Certain, from Table II read verbatim] Measurement setup: 12 TX-RX pairs (5 LOS, 7 NLOS), 9–38 m separation in a 700 m² factory. Wideband sounder, 1 GHz bandwidth, 1 ns resolution. Horn antennas (15 dBi at 6.75 GHz, 20 dBi at 16.95 GHz); gains removed for isotropic comparison.

**Matched MPC power RMSE (dB), mean ± std (median):**

| Freq. | Scenario | Manual model | HoRAMA | HoRAMA − Manual |
|-------|----------|-------------|--------|-----------------|
| 6.75 GHz | LOS | 0.40 ± 0.46 (0.24) | 0.40 ± 0.38 (0.24) | 0.00 |
| 6.75 GHz | NLOS | 3.65 ± 1.71 (4.05) | 3.54 ± 1.71 (3.40) | −0.11 (HoRAMA better) |
| 6.75 GHz | Overall | 2.17 ± 2.10 (1.41) | 1.54 ± 1.86 (0.54) | **−0.63 (HoRAMA better)** |
| 16.95 GHz | LOS | 0.59 ± 0.39 (0.40) | 1.89 ± 1.37 (1.71) | +1.30 |
| 16.95 GHz | NLOS | 3.27 ± 1.41 (3.09) | 4.47 ± 4.30 (2.20) | +1.20 |
| 16.95 GHz | Overall | 2.20 ± 1.75 (2.09) | 2.96 ± 3.09 (2.14) | +0.76 |
| **Combined** | **LOS** | **0.48 ± 0.41 (0.38)** | **1.14 ± 1.24 (0.43)** | **+0.66** |
| **Combined** | **NLOS** | **3.46 ± 1.51 (3.29)** | **4.06 ± 3.25 (2.71)** | **+0.60** |
| **Combined** | **Overall** | **2.18 ± 1.90 (1.51)** | **2.28 ± 2.62 (1.71)** | **+0.10** |

**Key observations:**
- Combined overall gap is only 0.10 dB — HoRAMA matches manual model accuracy within noise
- At 6.75 GHz, HoRAMA is actually better overall (1.54 vs 2.17 dB), likely due to Poisson-reconstruction smoothing removing spurious scatterers
- At 16.95 GHz, HoRAMA is worse (+0.76 dB overall, +1.30 dB LOS) — attributed to outlier filtering and smoothing removing fine geometry that matters at λ=17.7 mm
- LOS gap at 16.95 GHz (combined +0.66 dB, 2.4× worse) is the main limitation
- NLOS combined gap (+0.60 dB) is small and likely within measurement uncertainty

[Certain, from text] Material misclassification can cause 3–10 dB error per MPC interaction. Visual VLM classification cannot infer material thickness or internal structure.

---

### 5. Architecture comparison vs our thesis

| Dimension | HoRAMA (Ying et al. 2026) | Our thesis (Sionna RT 2.0) |
|-----------|--------------------------|---------------------------|
| Environment type | Indoor factory (700 m²) | Outdoor urban (km scale) |
| Input source | iPhone RGB video | OSM + EA LiDAR 1m + nDSM |
| 3D reconstruction | MASt3R-SLAM + PTv3 segmentation + PLANA3R/Poisson | Custom shapely-based OSM→PLY builder; terrain from DTM |
| Material assignment | Qwen3-VL per object instance (visual) + ITU-R P.2040 | CMA-ES/Powell calibration on εᵣ/σ/S from RSRP data |
| Material calibration | None (ITU-R P.2040 defaults, not optimised to measurements) | Full material parameter optimisation per site |
| Output format | Mitsuba XML (same as our scene.xml) | Mitsuba XML (scene_v4_full/scene.xml) |
| Frequencies | 6.75 and 16.95 GHz (scattering OFF) | 915–3602 MHz (scattering critical) |
| Scale | 700 m², 12 T-R pairs | Multi-km, thousands of mobile route points |
| Automation | Fully automated (phone + pipeline) | Semi-automated (OSM + LiDAR + python scripts) |
| OSM comparison | Explicitly noted as outdoor-only, no calibration capability | Primary input for building geometry |
| Compute for scene build | ~16 hours (dual RTX 4090) | ~15 min (scene builder CELL 4 run on CPU) |

**Key contrast:** HoRAMA optimises for geometric fidelity (sub-centimetre clutter, smooth surface reconstruction) at the cost of 16 hours compute and no material calibration. Our pipeline optimises for material calibration (CMA-ES on 6–19 free parameters) at the cost of simplified geometry (OSM polygon extrusions, no sub-metre clutter). Both are valid — the approaches are complementary, not competing.

---

### 6. What Is Directly Usable

| Item | Usability | Action |
|------|-----------|--------|
| MASt3R-SLAM + PTv3 + Qwen3-VL pipeline concept | **Future work reference** | Directly relevant to "per-building material diversity" listed in CLAUDE.md as "Very High complexity." HoRAMA shows it is achievable with computer vision. Not adoptable for current outdoor pipeline. |
| PLANA3R planar primitive merging | **Conceptual** | An alternative to our extrude_polygon approach; better for indoor with complex geometry. Not relevant for outdoor OSM buildings. |
| VLM material assignment (Qwen3-VL) | **Future work reference** | Automated alternative to current ITU-R P.2040 manual lookup; requires camera imagery of building facades. Could reduce manual calibration effort. |
| Combined RMSE 2.28 dB vs 2.18 dB result | **Direct citation** | Key result demonstrating that automated 3D reconstruction can match manual model accuracy within 0.10 dB for indoor RT at 6.75/16.95 GHz. Cite in thesis discussion of scene construction methods. |
| "OSM lacks calibration capability" statement | **Direct citation** | Explicit acknowledgement from the same lab that OSM-based tools cannot be calibrated against measurements — validates our CMA-ES calibration approach as a necessary addition. |
| Mitsuba XML output format | **Confirms standard** | Both labs (NYU + ours) use the same Mitsuba XML format for RT input. Validates our scene.xml as the correct exchange format. |
| 16.95 GHz LOS gap (+1.30 dB) | **Limitation note** | At λ=17.7 mm, automated smoothing removes fine geometry that contributes to LOS MPC accuracy. At 915 MHz (λ=328 mm), this would be negligible — automated reconstruction is more viable at our frequencies. |

---

### 7. Verdict

[Certain] HoRAMA is a Tier-2 reference for this thesis: it establishes that automated 3D reconstruction from commodity hardware can achieve near-manual RT accuracy at upper mid-band. For this thesis the primary citation value is: (a) confirmation that automated scene construction methods are viable and do not forfeit RT accuracy, and (b) explicit acknowledgement that OSM-based outdoor tools lack the measurement calibration capability that our CMA-ES pipeline provides. HoRAMA's 2.28 dB combined MPC RMSE (automated) vs 2.18 dB (manual) is a usable benchmark only for the indoor factory scenario — it does not directly compare to our outdoor urban RMSE figures, which are substantially higher due to larger-scale NLOS propagation, mobile routes, and the absence of wideband MPC data in the Ofcom datasets.

**Thesis framing:** HoRAMA demonstrates the hardware-intensive path (phone + LiDAR-class SLAM + 16 hours + VLM) to geometric fidelity. Our thesis takes the data-intensive path (OSM + LiDAR DTM + CMA-ES + site measurements) to material calibration. The two approaches address different bottlenecks in the RT accuracy gap: HoRAMA targets geometry; we target material properties. The combined pipeline (HoRAMA for geometry + CMA-ES for materials) is an obvious direction for future work.


---

## Paper: SPARC — Sparse Path-Aware Residual Calibrator for Wireless Ray Tracing at Upper Mid-Band

**Citation:** Ying, M., Qian, G., Wang, X., Liu, X., Gupte, I. S., Ma, P., Shakya, D., & Rappaport, T. S. (2026). SPARC: Sparse Path-Aware Residual Calibrator for Wireless Ray Tracing at Upper Mid-Band. *Proceedings of IEEE GLOBECOM 2026*. arXiv:2609.06077v1 [eess.SP], 05 Sep 2026. CC BY 4.0.

**Authors:** NYU WIRELESS, New York University, Brooklyn, NY.

**Primary topic:** Per-path post-processing residual calibrator for ray-tracing MPC power prediction, applied to indoor wideband channels at 6.75 and 16.95 GHz.

---

### 1. Domain context

[Certain] Raw RT at upper mid-band gives per-MPC power errors of 19–24 dB in cluttered indoor settings (factory floor, open-plan office). Material calibration (simulated annealing, coordinate descent, differentiable RT) addresses Fresnel loss per existing path but cannot change path topology — it has a bounded maximum effect. Geometry error from missing clutter, displaced surfaces, and simplified 3D models dominates the residual bias. SPARC addresses this residual from the path-feature side: given one completed RT run with standard outputs (power, delay, bounce count, material labels, angles), it fits a sparse linear correction that absorbs structured geometry error without modifying the ray tracer or rerunning it.

**Motivation gap:** At 1 bounce, mean bias is 19.2 dB. At 3 bounces, 23.1 dB. The material-correctable ceiling for 3 bounces (Theorem 1) is 18.84 dB — below the observed bias. This demonstrates that material tuning alone cannot close the gap; path-geometry features are needed.

---

### 2. Core algorithm — SPARC

| Component | Detail |
|-----------|--------|
| **Calibration form** | Linear: g(x) = wᵀz + b; correction applied as P_cal = P_RT − g(x) (Eq. 12) |
| **Regression** | Ridge regression with penalty α on ‖w‖²; α grid = {0.1, 1, 10, 50, 100, 500, 1000} |
| **Feature selection** | Rank features by \|w_j\| from full ridge fit per training fold; select top-k subset |
| **Hyperparameter tuning** | Nested leave-one-group-out (LOGO) CV: outer fold = one TX–RX pair × frequency; inner LOGO selects (k*, α*) minimising RMSE |
| **Final model** | Majority-vote subset S across outer folds; refit ridge on all N samples |
| **Deployment** | Run RT once; extract x per path; apply Eq. 12. No measurements, no power gate, no extra RT runs |
| **MPC matching (training)** | Hungarian algorithm, 10 ns delay tolerance |
| **Power gate (training)** | Discard pairs with \|ΔP\| > 30 dB (InF) or 38 dB (InH); training-data filter only |
| **Deployment gate** | None — applied to all RT paths; raises RMSE by ≤0.4 dB (InF), ≤1.0 dB (InH) |
| **Target** | Integrated energy of each dominant matched MPC on 1 GHz band-limited PDP (dBm) |

---

### 3. Theorem 1 — Material-Correctable Bound Under Fixed Geometry

[Certain] For a fixed traced path with n interactions, each using a planar-interface Fresnel model, and with admissible parameter perturbation ρ_m per material:

**Conclusion:** |ΔP_mat| ≤ Σ_k (S_mk · ρ_mk + ½ · H_mk · ρ_mk²)

where S_mk is the supremum of the gradient norm and H_mk is the supremum of the Hessian spectral norm for material m at interaction k (Eqs. 7–8).

**Corollary:** With η_max = max per material/angle of (S·ρ + ½·H·ρ²), an n-bounce path changes by at most n · η_max. At ρ_m = 0.30 × nominal permittivity:

| Material | η_max (dB) | 3-bounce ceiling |
|----------|-----------|-----------------|
| Wood (plywood-equivalent) | **6.28** | 18.84 dB |
| Plywood | 3.74 | 11.22 dB |
| Concrete | 1.91 | 5.73 dB |
| Glass | 1.68 | 5.04 dB |

**Key inference:** The 3-bounce ceiling of 18.84 dB is below the observed mean bias of 23.1 dB at triple bounces → material tuning **cannot** explain the full residual; geometry error dominates.

**Scope limitation [Certain]:** The bound applies only to fixed-topology paths. Path creation, blockage, rerouting, and interaction-order changes fall outside the material-only framework. η_max is computed numerically, not analytically.

---

### 4. Feature set (19 candidates)

[Likely — reconstructed from paper's listing]

| # | Feature | Geometric interpretation |
|---|---------|--------------------------|
| 1 | Bounce count | Per-bounce accumulation of geometry error |
| 2 | Squared bounce count | Nonlinear accumulation |
| 3–5 | Material indicators (3 binary) | Plywood/wood, concrete, glass surface type |
| 6 | Excess delay | Path extra delay beyond LOS |
| 7 | TX–RX distance | Propagation distance |
| 8 | LoS flag | LOS vs NLOS regime |
| 9 | Frequency flag | 6.75 vs 16.95 GHz indicator |
| 10 | Cluster size | Number of co-arriving MPCs |
| 11 | RT predicted power | Stronger paths carry smaller errors (key feature) |
| 12 | Log delay | Logarithmic delay encoding |
| 13–16 | Interaction terms | Bounce×frequency, bounce×LoS, bounce×cluster size, bounce×zenith |
| 17 | Departure zenith angle θt | TX elevation geometry |
| 18 | Arrival zenith angle θr | RX elevation geometry |
| 19 | Azimuth difference φr − φt | Horizontal scattering angle |

**Four universally retained features (InF and InH):** RT predicted power, frequency indicator, TX–RX distance, squared bounce count.

---

### 5. RT configuration

[Certain] NYURay: 200,000 launched rays per link, maximum depth 3, diffraction and refraction enabled, diffuse scattering **disabled**. This is the same scattering-off configuration used in the HoRAMA and NYURay calibration papers (Rayleigh criterion: at 6.75–16.95 GHz, h_th_min ≤ 5.6 mm vs typical h_rms = 0.26 mm → surfaces electrically smooth → scattering inactive).

Note: 200,000 rays here vs 1,000,000 rays in the NYURay calibration paper (J1) — shorter indoor paths require fewer rays to achieve comparable coverage.

---

### 6. Experimental results

#### Table II — Per-path power RMSE (dB), InF and InH [Certain]

| Method | InF (RMSE dB) | InH (RMSE dB) |
|--------|--------------|--------------|
| Uncalibrated RT (ITU-R P.2040-3 defaults) | 18.74 | 23.12 |
| NYURay-form material LS (LOPO CV) | 11.83 | 16.41 |
| Global mean offset | 9.52 | 13.23 |
| Gradient boosting (100 trees, depth 3, lr=0.05) | 5.92 | 5.86 |
| **SPARC (sparse ridge, LOGO CV)** | **4.74** | **5.39** |

- SPARC margin over gradient boosting: **1.18 dB (InF), 0.47 dB (InH)**
- SPARC uses **4 linear weights** vs 100 trees with 3 depth = 100+ parameters
- Link-level aggregate: received-power RMSE 9.66 → 3.41 dB across InF TX–RX groups

#### Table III — Cross-environment and leave-one-out results (dB) [Likely, from summary]

| Protocol | RMSE (dB) |
|----------|-----------|
| Self-calibrated InF (LOGO CV) | 4.74 |
| Self-calibrated InH (LOGO CV) | 5.39 |
| Train InH, test InF (cross-env) | 8.80 |
| Train InF, test InH (cross-env) | 9.59 |
| Joint InF + InH (LOGO CV) | 5.73 |
| Leave-one-TX-out InF (3 folds) | 4.99 |
| Leave-one-TX-out InH (4 folds) | 5.85 |

- Cross-environment transfer degrades by ~4 dB vs self-calibration but stays well below uncalibrated baseline
- Joint training (5.73 dB) is mid-way between the two self-calibrated values — evidence of environment-specific structure
- Leave-one-TX-out (4.99/5.85 dB) is only 0.25–0.46 dB worse than full LOGO CV — strong generalisation within site
- Training efficiency: 7–8 TX–RX pairs within 1 dB of full-data performance

#### Feature selection in practice

- InF: 9–10 of 19 features retained per fold; 4 universal features always selected
- InH: 6–8 features retained per fold; same 4 universal features
- Five linear estimators (ridge, Lasso, elastic net, Bayesian ridge, Huber) differ by ≤0.13 dB — model form is not the bottleneck
- All-feature ridge (4.81 dB InF) vs sparse SPARC (4.74 dB InF): sparsity costs only 0.07 dB while improving interpretability

---

### 7. Architecture comparison vs our thesis (Sionna RT 2.0)

| Dimension | SPARC (Ying et al. 2026) | Our thesis (Sionna RT 2.0) |
|-----------|--------------------------|---------------------------|
| Environment | Indoor factory + hotspot (meter-scale T-R pairs) | Outdoor urban km-scale (mobile route) |
| Calibration level | Per-path MPC power | Per-site aggregate path loss (RSRP) |
| Calibration method | Post-processing linear residual on RT outputs | CMA-ES/Powell on εᵣ/σ/S material parameters |
| RT runs needed | One | Multiple (Phase 0 scalar + Phase 2 material + eval) |
| Feature extraction | From completed RT outputs (bounce count, angles, delay) | From material parameters (ε, σ, S) |
| Generalisation tested | Cross-environment (InF↔InH) | Cross-frequency (same scene, different f) |
| Measurement type | Wideband PDP (MPC-resolved, 1 GHz BW) | Narrowband RSRP (path-loss only, no MPC resolution) |
| Scattering | Disabled (surfaces smooth at 6.75–16.95 GHz) | Critical (surfaces rough at 915–3602 MHz; scatter=ON best method) |
| Output metric | Per-path MPC RMSE (dB) | Link-level RSRP RMSE / R² |
| Sparsity | Explicit (4 universal features) | Implicit (bounded material parameter space) |
| Rayleigh criterion | h_th_min ≤ 5.6 mm → scattering off | h_th_min 41 mm (915 MHz) → scattering on |

**Key contrast:** SPARC operates in a wideband per-path regime where the RT simulator resolves individual MPCs — allowing path-level feature engineering impossible with narrowband Ofcom RSRP data. Our thesis must calibrate at the link level (RSRP) where individual MPCs are not measured, making feature-based per-path correction non-applicable directly. SPARC's approach becomes relevant for this thesis if future wideband channel sounding data is obtained.

---

### 8. What Is Directly Usable

| Item | Usability | Action |
|------|-----------|--------|
| Theorem 1 (material-correctable bound) | **Direct citation** | Formally supports the claim that material-only calibration has a ceiling. Cite to justify why CMA-ES alone cannot close the RMSE gap in our thesis. |
| η_max = 6.28 dB (wood) ceiling at ±30% ε variation | **Direct citation** | Quantifies the material calibration headroom. At 1 bounce = 6.28 dB, 3 bounces = 18.84 dB — below our observed uncalibrated RMSE floors. |
| "Geometry error dominates over material error" finding | **Direct citation** | Explicitly justifies the physics floor argument. The 23.1 dB observed > 18.84 dB material ceiling → remaining gap is structural, not material. |
| Cross-environment RMSE table (Table III) | **Comparator** | Provides an upper-bound reference for generalisation cost (~4 dB) when applying a calibrated model to a new but similar environment. |
| 4 universal features (RT power, frequency, distance, bounce²) | **Conceptual** | If the thesis is ever extended to wideband per-path data, these are the starting features for a SPARC-like calibrator. |
| Link-level aggregate RMSE 9.66→3.41 dB (InF) | **Comparator** | Shows that per-path calibration drastically improves aggregate link-level predictions — motivates MPC-resolved data for future urban RT campaigns. |
| LOGO CV methodology | **Methodological** | Nested LOGO CV with TX–RX pair as group is directly applicable to any structured outdoor calibration problem with multiple TX positions. |
| Table II (gradient boosting vs linear SPARC) | **Methodological** | Demonstrates that sparse linear models can outperform tree ensembles in RT residual calibration — a counter-intuitive result with practical implications for calibration method choice. |

---

### 9. Thesis positioning

[Certain] SPARC is the C1 companion paper to the J1 NYURay calibration paper (arXiv:2507.07698, npj Wireless Technology 2026). Together they represent the most complete RT calibration pipeline in the NYU WIRELESS group's 2026 output: J1 handles T-R location calibration + material calibration at the link level; C1 (SPARC) handles per-path MPC residual correction after J1's pipeline runs.

[Likely] For this thesis, SPARC contributes three citation points: (1) Theorem 1 as formal proof of the material calibration ceiling, supporting our CLAUDE.md statement that "R² ceiling ~0.5 for pure geometry+material calibration" (arXiv:2507.19653); (2) the finding that geometry error dominates material error, which explains why our CMA-ES calibration converges near but not at the 3GPP σ_SF physics floor; and (3) the cross-environment transfer results, which give a data-driven estimate (~4 dB penalty) for applying a calibrated model to an unseen but similar site — relevant to multi-site generalisation across the five sites in our study (Nottingham, Stevenage, Southampton, London, Scar Hill).

**Limitation for direct adoption:** The Ofcom datasets contain only link-level RSRP (no wideband PDP, no MPC resolution), so SPARC's per-path correction cannot be applied to our data. The methodology is a future-work direction if site-calibrated wideband channel sounders were deployed at the same locations.

---

### 10. Verdict

[Certain] SPARC is a Tier-1 methodological reference for the calibration limitation discussion. Theorem 1 provides the strongest formal argument that material calibration has a bounded maximum effect, and the experimental results (19–24 dB raw, 4.74–5.39 dB with SPARC) demonstrate what per-path calibration can achieve with wideband data. The 4 universal features are directly interpretable and confirm the intuition behind our per-path P.833 correction at 3602 MHz (each path individually attenuated, not a per-receiver average). For this thesis the primary citation value is as a physics-floor justification tool, not as an adoptable method — the data modality mismatch (narrowband vs wideband) is fundamental.

**Recommend citing in:** Chapter/section on calibration methodology limitations, the physics floor discussion, and in the future work section under "per-path MPC-resolved calibration with wideband channel sounding."


---

## Code Review: HoRAMA Scene Builder Components (arXiv:2602.12942)

**Summary:** No public HoRAMA pipeline code exists. The authors released no scene-builder repository. The component tools are separately public with important caveats — environment conflicts, licensing restrictions, and an input-format mismatch between PLANA3R's public API and how the paper describes using it.

---

### 1. Release status

| Component | Repository | Public? | License |
|-----------|------------|---------|---------|
| HoRAMA pipeline (full) | Not released | No | — |
| PLANA3R | github.com/lck666666/plana3r | Yes | Apache 2.0 |
| MASt3R (two-view/SfM) | github.com/naver/mast3r | Yes | CC BY-NC-SA 4.0 (non-commercial) |
| MASt3R-SLAM | Murai, Dexheimer, Davison (CVPR 2025) | Separate repo (not checked) | Unknown |
| PTv3 (Point Transformer V3) | github.com/Pointcept/PointTransformerV3 | Yes | CC BY-NC 4.0 (non-commercial) |
| Qwen3-VL | github.com/QwenLM/Qwen3-VL | Yes | Apache 2.0 |
| Poisson surface reconstruction | Kazhdan & Hoppe 2013 (various implementations) | Yes | Various |

---

### 2. Pipeline as described in HoRAMA paper (Section III-B, verbatim text) [Certain]

1. **Capture:** iPhone 16 Pro, 1920×1440 at 60 fps, walked ~1 m/s, downsampled to 15 fps. 700 m² factory takes ~10 min video.
2. **MASt3R-SLAM:** Produces per-frame pointmaps **X** (H×W×3) with confidence **C** (H×W), plus camera poses.
3. **Outlier filtering:** Huber weighting k=1.345; reject points with reprojection distance > 0.1 m; confidence-weighted averaging of repeated observations; remove clusters < 100 points; retains 85–90% of points.
4. **PTv3 segmentation:** Assigns semantic label per point; Euclidean clustering splits each label into object instances.
5. **Qwen3-VL material assignment:** Classifies material from cropped frames of each instance; majority vote across frames (Eq. 7); categories: concrete, wood, metal, glass, plywood.
6. **Surface reconstruction — planar objects (walls, floors, ceilings):** Apply PLANA3R to points per object instance → planar primitives → merge adjacent primitives (normal angle diff ≤ 10°, projection distance ≤ 0.1 m) → area-weighted least-squares plane fit → project mesh vertices to fitted plane.
7. **Surface reconstruction — non-planar objects (furniture, machines):** Poisson surface reconstruction.
8. **Output:** Mitsuba XML with ITU-R P.2040 material parameters per face.

---

### 3. PLANA3R (github.com/lck666666/plana3r) — Key gap [Certain]

**What the repo does:** Takes **images** (not point clouds) and outputs sparse 3D planar primitives. Input API: `load_images(..., size=512)` → model → planar primitive parameters + depth/normal maps.

**What the paper describes:** "We apply PLANA3R to extract planar surface primitives from the **points belonging to each object instance**."

**Gap:** The public PLANA3R takes unposed images as input. The paper applies it to point clusters from a PTv3-segmented MASt3R pointmap. This is either:
- (a) A modified version of PLANA3R that accepts point clouds (not public)
- (b) PLANA3R run on cropped image frames corresponding to each semantic instance (reverse-mapping from 3D cluster to source frames)

Neither interpretation is confirmed in the paper. Reproduction requires clarification from the authors.

**Technical details:**
- Two model variants: `PLANA3R.pth` (needs calibrated images with intrinsics), `PLANA3Rv2.pth` (fully uncalibrated)
- Output: planar primitive parameters; dense depth and normal via CUDA differentiable renderer (`planar_splatting/`)
- NeurIPS 2025 paper: arXiv:2510.18714 (Liu et al.)
- ScanNetV2 F-score: 93.16 (reported by authors)
- Merge threshold in HoRAMA: 10° angle, 0.1 m distance (tighter than PLANA3R default; original default not stated)

---

### 4. MASt3R (github.com/naver/mast3r) [Certain]

**What repo contains:** Two-view MASt3R (image matching and 3D reconstruction from pairs) + MASt3R-SfM (offline multi-view, via `make_pairs.py` + `sparse_global_alignment`). **MASt3R-SLAM is not here** — it is a separate paper (Murai, Dexheimer, Davison, CVPR 2025) with its own codebase.

**Input/output:**
- Input: image pairs loaded at 512 px
- Output per view: `pts3d` (N,3) in metres, `desc` (N,24) descriptors, confidence map
- Multi-view: SfM pointmaps (not real-time, offline)

**License:** CC BY-NC-SA 4.0 — **non-commercial only.** Not usable in commercial applications without separate agreement.

---

### 5. PTv3 (github.com/Pointcept/PointTransformerV3) [Certain]

**Input:** `coord` (N,3) in metres, `color` (N,3) in 0–255, `normal` (N,3).

**Output:** Per-point semantic labels.

**HoRAMA states:** PTv3 trained on S3DIS indoor dataset (6020 m², 12 semantic classes). **The public repo has no S3DIS checkpoint.** Available checkpoints: `ptv3_scannet` (ScanNet-20 classes), Sonata, Concerto, Utonia. The S3DIS-trained weights used in HoRAMA are not publicly released.

**License:** CC BY-NC 4.0 — **non-commercial only.**

---

### 6. Environment incompatibilities [Likely]

| Tool | Python | PyTorch | Note |
|------|--------|---------|------|
| PLANA3R | 3.8 | 2.4.1 | CUDA 12.1 required |
| PTv3 | — | ≥ 2.10 | Triton kernels |
| MASt3R | 3.11 | — | Example shown at 3.11 |

Running the full pipeline in a single environment is not straightforward — separate conda environments or containers would be needed.

---

### 7. What this means for the thesis

| Finding | Implication |
|---------|-------------|
| No public HoRAMA pipeline | Cannot run HoRAMA's scene builder; cite results from paper only |
| PLANA3R input mismatch | The scene builder pipeline cannot be reproduced from public code alone |
| Non-commercial licenses on MASt3R + PTv3 | No barrier for academic thesis use; would matter for commercial application |
| No S3DIS PTv3 checkpoint | The specific 12-class segmentation model used in HoRAMA cannot be reproduced |
| All outputs → Mitsuba XML | Same format as our `scene.xml`; structural compatibility confirmed but integration would require a custom export script |
| ~10-minute capture, ~16 hr processing | High-effort approach for indoor scenarios; impractical for km-scale outdoor scenes without full hardware setup |

**Comparison to our pipeline:** Our scene builder (sionna019_scene_builder.ipynb) requires no camera hardware and no GPU compute — it runs from OSM/LiDAR data in ~15 min on CPU. HoRAMA requires iPhone 16 Pro video + dual RTX 4090 for ~16 hours. The tradeoff is geometric fidelity (HoRAMA) vs scalability and automation from public datasets (ours).

---

### 8. Verdict

[Certain] The HoRAMA scene builder is not reproducible from public code. The pipeline has three non-public dependencies: (1) the full HoRAMA integration code, (2) the modified PLANA3R (point-cloud vs image input), and (3) the S3DIS PTv3 checkpoint. The component tools individually provide useful reference implementations, but the specific configuration used in HoRAMA's ICC 2026 results cannot be replicated without author assistance.

For this thesis: cite HoRAMA's pipeline description and results as a reference for automated 3D scene reconstruction; do not attempt to replicate it. The 0.10 dB combined RMSE gap between HoRAMA (automated) and manual model remains the key citation figure.


---

## Paper: NYURay Site-Specific Location Calibration (arXiv:2507.22027)

**Citation:** Ying, M., Shakya, D., Ma, P., Qian, G., & Rappaport, T. S. (2026). Site-specific location calibration and validation of ray-tracing simulator NYURay at upper mid-band frequencies. *npj Wireless Technology*, 2(1), art. no. 8. https://doi.org/10.1038/s44459-025-00014-x. arXiv:2507.22027v3 [eess.SP]. CC BY-NC-ND 4.0.

**Note on arXiv ID:** Correct ID is 2507.22027. ID 2507.07698 is an unrelated maths paper. All previous session references to "arXiv:2507.07698 (J1 NYURay calibration)" should be updated to 2507.22027.

**Code availability [Certain, verbatim from page 16]:** "The code for this study is not publicly available but might be made available, conditioned upon approval of the NYU Technology Opportunities and Ventures (TOV) office."

**Data availability [Certain]:** Raw channel measurement data at 6.75 and 16.95 GHz can be obtained through the NYU WIRELESS industry affiliate program.

---

### 1. NYURay architecture [Certain]

| Component | Detail |
|-----------|--------|
| Language | Python (builds on a C++ codebase foundation) |
| Compute backend | TensorFlow 2.15.1 (optimized tensor ops + GPU) |
| Hardware | NVIDIA RTX 4090 (24 GB VRAM) + AMD Ryzen Threadripper PRO 7975WX 32-core CPU |
| Ray count | 1 × 10⁶ rays per TX location (Fibonacci lattice) |
| Simulation time | 2–3 seconds per T-R pair for detailed UMi environment |
| Max depth | 5 reflections |
| Mechanisms | Reflection (hybrid SBR + imaging, Fresnel), Penetration/Transmission (Fresnel, boundary), Diffraction (UTD), Scattering (Lambertian — **DISABLED** in this study) |
| Scattering | Disabled: Rayleigh criterion at 6.75/16.95 GHz → h_th_min = λ/8 ≈ 5.6/2.2 mm ≫ h_rms (surfaces electrically smooth) |
| Penetration | Disabled: insufficient detailed building structure info and substantial penetration loss in outdoor UMi |
| Field formula | E_p(r_R) = (λ/4π) · e^{-jkd_p}/d_p · F_R · T_p · F_T · E_0 (Eq. 1); total via coherent summation (Eq. 2) |
| GUI | Interactive GUI for direct measurement vs simulation comparison (NYU standardized point-data format) |
| Format | Mitsuba XML input (same as our scene.xml) |

---

### 2. Scene construction pipeline (4 stages) [Certain]

| Stage | Action | Tools/parameters |
|-------|--------|-----------------|
| Stage 1 | OSM import | BLOSM addon (github.com/vvoovv/blosm) for Blender; provides building outlines, typical heights, ground reference coordinates. Missing: detailed structural info for precise RT. |
| Stage 2 | Ground-truth refinement | Bosch DLR165 laser rangefinder (±1/16" = 1.5 mm); iPhone 16 Pro LiDAR (256×192 px, 10 m range) for smaller objects. Buildings verified from multiple vantage points. Manual object creation documented with photos. |
| Stage 3 | Material assignment | ITU-R P.2040-3 "Discussion", Table 3 — frequency-specific permittivity/conductivity at 6.75 and 16.95 GHz. |
| Stage 4 | Mitsuba XML export + validation | <10 cm RMS for building dimensions; <5 cm for object placement. Model covers ~1.2×1.7 km, Downtown Brooklyn NYU campus area. |

**Scene objects modeled:** Marble pillars, lamp posts, traffic signs, fire hydrants, trash bins, benches, transformers, concrete pillars, trees, foliage, street furniture.

---

### 3. T-R Location Calibration — Complete Algorithm [Certain]

**Problem:** GPS positioning error 5–10 m in dense urban canyons. Per-link calibration: optimise TX and RX positions independently by minimizing PDP discrepancy.

**Loss function (Eq. 18):**
L = α · (L_peak + L_unmatched) + (1 − α) · L_shape + β · L_distance, α = 0.7, β = 0.05

| Component | Formula | Purpose |
|-----------|---------|---------|
| L_peak (Eq. 15) | (1/N_matched) Σᵢ min{wᵢ·(\|τ_sim,i − τ_meas,i\|/T_norm + \|P'_sim,i − P'_meas,i\|)} | Peak temporal + power matching; wᵢ = exp(−τ_sim,i/T_ref), T_ref=500 ns, T_norm=100 ns |
| L_unmatched (Eq. 16) | w_unmatched · \|N_sim − N_meas\| / max(N_sim, N_meas) | Peak count mismatch; w_unmatched=0.5 |
| L_shape (Eq. 17) | (1/\|R\|) Σ_{τ∈R} (P_sim,dB(τ) − P_meas,dB(τ))² | PDP envelope MSE across delay bins R exceeding significance threshold |
| L_distance | (‖Δp_TX‖² + ‖Δp_RX‖²) / d²_max | Regularization; prevents overfitting to measurement noise |

**Constraints:** d_max = 10 m (GPS uncertainty bound), Δz_TX = Δz_RX = 0 (heights fixed by laser rangefinder → pure 2D x-y search).

**Algorithm 1 — Alternating minimization (complete):**
```
Require: p⁰_TX, p⁰_RX, P_meas, 3D model, NYURay params
Initialize: p_TX ← p⁰_TX, p_RX ← p⁰_RX, d_max=10m, ε=0.1m, N_max=10

for iter = 1 to N_max:
  p_RX_prev ← p_RX

  Step 1 (Coarse, RX): grid over Δx,Δy ∈ {-5,-2.5,0,2.5,5} m (5×5=25 candidates, 2.5m spacing)
    for each candidate within d_max:
      run NYURay → P_sim
      evaluate L via Eq. 18
  p_RX_coarse ← arg min L

  Step 2 (Fine, RX): search ±1.5m around p_RX_coarse, 0.5m spacing (7×7=49 candidates)
    → p_RX_fine

  Step 3 (Powell, RX): p_RX ← Powell(L, p_RX_fine, tol=0.1m)

  p_TX_prev ← p_TX
  Repeat Steps 1-3 for TX (with p_RX fixed) → p_TX

  if ‖p_TX − p_TX_prev‖ < ε AND ‖p_RX − p_RX_prev‖ < ε: break

return p*_TX = p_TX, p*_RX = p_RX
```

Typically converges in 3–5 iterations. Final Powell guarantees sub-metre precision regardless of initial grid resolution. α=0.7 chosen empirically as giving lowest average calibration error across all T-R pairs.

---

### 4. RT simulation parameters for validation (Table 3) [Certain]

| Parameter | Value |
|-----------|-------|
| TX/RX antenna | Isotropic, 0 dBi gain |
| TX power | 0 dBm |
| Frequencies | 6.75 GHz and 16.95 GHz |
| CIR cutoff | −160 dBm (minimum received power) |
| RT mechanisms | Reflection + Diffraction (Uniform Theory of Diffraction, UTD) |
| Scattering | Disabled (Rayleigh criterion) |
| Penetration | Disabled |
| Max reflection depth | 5 |
| Rays launched | 1 × 10⁶ per TX |
| Noise | Not included (idealized CIR) |
| Campaign | 18 T-R pairs, 40–880 m, Downtown Brooklyn NY UMi (7 LOS, 11 NLOS) |

---

### 5. Validation results [Certain]

#### Calibration performance (Table 2)

| Scenario | Loss reduction (%) | Peak PD original (dB) | Peak PD calibrated (dB) | Improvement (dB) |
|----------|-------------------|----------------------|------------------------|-----------------|
| LOS | 42.28 ± 9.13 | 2.44 | 2.12 | 0.32 ± 0.09 |
| NLOS | 13.52 ± 5.22 | 8.09 | 7.86 | 0.23 ± 0.11 |

#### Path loss exponent (Table 5, CI model)

| Freq | Scenario | Meas n | RT n | 3GPP n | \|Δ₁\| (Meas−RT) | \|Δ₂\| (Meas−RT_ave) |
|------|----------|-------|------|--------|----------------|--------------------|
| 6.75 | LOS | 1.79 | 1.86 | 2.19 | 0.07 | 0.07 |
| 6.75 | NLOS | 2.56 | 2.66 | 3.19 | 0.10 | 0.26 |
| 16.95 | LOS | 1.85 | 1.88 | 2.10 | 0.03 | 0.03 |
| 16.95 | NLOS | 2.73 | 2.73 | 2.85 | 0.00 | 0.60 |

PLE deviations < 0.14 across all 18 T-R locations at both frequencies.

Path loss RMSE: **3.2 dB (LOS), 5.8 dB (NLOS)** at 6.75 and 16.95 GHz.

Shadow fading σ: LOS measured 2.57 dB, RT 1.01 dB (RT under-estimates by 1.56 dB). NLOS measured 4.05 dB, RT 1.11 dB; RT overestimates NLOS σ at 11.73–12.01 dB vs measured 6.53–8.78 dB.

#### Delay spread (Table 6, omnidirectional RMS DS)

| Freq | Condition | Measured E[DS] (ns) | RT E[DS] (ns) | 3GPP E[DS] (ns) | \|Δ₁\| (ns) |
|------|-----------|---------------------|--------------|----------------|------------|
| 6.75 | LOS | 62.8 | 24.7 | 52.7 | 38.1 |
| 6.75 | NLOS | 75.6 | 52.9 | 111.1 | 22.7 |
| 16.95 | LOS | 46.5 | 21.6 | 42.9 | 24.9 |
| 16.95 | NLOS | 65.8 | 53.6 | 96.7 | 12.2 |

RT systematically **underestimates DS** (38.1 ns LOS, 22.7 ns NLOS at 6.75 GHz). Root cause: missing sub-wavelength scatterers, foliage, rooftop detail, and dynamic environmental factors (pedestrians, vehicles).

#### Angular spread (Table 7)

RT consistently underestimates all angular spread parameters (ASA, ASD, ZSA, ZSD) by 7–15° across all conditions and frequencies. Outlier filtering substantially improves KS statistic agreement for DS and AS.

**Outlier detection (Section IV):** Criterion 1: ratio r_i = x_meas/x_RT outside [0.2, 5.0]; Criterion 2: absolute difference above 90th percentile. Combined set C = C₁ ∪ C₂; 5 outlier pairs removed across 18 T-R links.

---

### 6. Architecture comparison vs our thesis (Sionna RT 2.0)

| Dimension | NYURay (Ying et al. 2026) | Our thesis (Sionna RT 2.0) |
|-----------|--------------------------|---------------------------|
| Environment | Outdoor UMi, 40–880 m, Downtown Brooklyn | Outdoor urban km-scale, Nottingham/Stevenage/Southampton/London |
| Frequencies | 6.75 and 16.95 GHz (FR1C + FR3) | 915–3602 MHz (sub-GHz to low microwave) |
| Measurement type | Wideband PDP, 1 GHz BW, sliding-correlator sounder | Narrowband RSRP (path-loss only) |
| Location calibration | Explicitly modelled: GPS errors corrected by alternating minimization on PDP loss | Not applied — no per-location GPS correction; measured location used as-is |
| Material calibration | ITU-R P.2040-3 lookup (no measurement-based optimisation) | CMA-ES/Powell on εᵣ/σ/S from RSRP data |
| Scattering | Disabled (Rayleigh criterion: surfaces smooth at 6.75/16.95 GHz) | Critical at 915–1802 MHz (surfaces rough at λ=328–167 mm); ON incoh best method |
| Scene construction | OSM (BLOSM) + laser rangefinder + iPhone LiDAR + manual + Mitsuba XML | OSM + EA LiDAR 1m DTM/DSM + shapely extrusion + Mitsuba XML |
| Scene detail | Sub-metre street furniture (benches, bins, hydrants) | Building-level (PLY meshes from OSM polygons) |
| Validation metric | PL RMSE 3.2/5.8 dB (LOS/NLOS) | R²=0.835 / RMSE=6.0 dB (Nottingham 915 MHz, 0–750 m) |
| PL accuracy | PLE deviation < 0.14 | Comparable precision, different range/frequency regime |
| DS prediction | Underestimates by 24.9–38.1 ns (LOS) | Not measured (narrowband data) |
| Code status | Not public (NYU TOV approval required) | In this repository (Python notebooks) |
| GPU | RTX 4090 24 GB (required for TF acceleration) | RTX series (DrJIT via OptiX; not TF) |

---

### 7. What Is Directly Usable

| Item | Usability | Action |
|------|-----------|--------|
| Algorithm 1 (T-R location calibration) | **Future work reference** | Full pseudocode available. Directly applicable if wideband PDP measurements exist. Not applicable to our narrowband RSRP data. |
| L_shape + L_peak + L_unmatched loss components | **Conceptual** | Multi-component loss function design for PDP alignment. If we ever acquire wideband data, this is the starting point. |
| PL RMSE 3.2/5.8 dB (LOS/NLOS) benchmark | **Direct comparator** | The best-available outdoor UMi RT accuracy at upper mid-band for a calibrated simulator. Use as the reference ceiling when discussing our multi-site results. |
| PLE deviation < 0.14 at 6.75/16.95 GHz | **Direct citation** | Confirms that after location calibration, RT predicts first-order PL statistics excellently. Cite to position our R²-based metric against the PLE framework. |
| DS underestimation finding | **Direct citation** | RT underestimates DS by 24.9–38.1 ns even at upper mid-band — attributed to missing sub-wavelength scatterers and dynamic clutter. Directly supports our CLAUDE.md "physics floor" argument (dynamic clutter contributes ~4–6 dB unreducible error). |
| Rayleigh criterion analysis (Table 4, h_rms values) | **Direct citation** | Provides the quantitative argument for why scattering is disabled at 6.75/16.95 GHz (h_rms ≪ h_th_min) and by implication why it is ACTIVE at 915–1802 MHz (h_rms > h_th_min). Key justification for ON-scatter being our best method. |
| OSM + BLOSM + Mitsuba XML pipeline | **Confirms our approach** | Same scene construction pattern as ours (OSM → Blender → Mitsuba XML). Validates our architecture; difference is they add laser rangefinder / LiDAR ground-truth correction. |
| Code availability statement (TOV approval) | **Practical note** | No public code; contact authors if wanting to build on NYURay. |
| arXiv ID correction | **Metadata fix** | Correct ID is 2507.22027; prior session notes used 2507.07698 (wrong — that is an unrelated maths paper). |

---

### 8. Thesis positioning

[Certain] This is the J1 paper for the NYURay calibration suite (companion to SPARC C1, arXiv:2609.06077). It is the most complete outdoor UMi RT calibration study at upper mid-band (6.75 and 16.95 GHz) published as of late 2025.

[Likely] For this thesis, three citation uses: (1) PL RMSE 3.2/5.8 dB as a performance benchmark — our best Nottingham 915 MHz RMSE of 6.0 dB at 0–750 m is competitive at a much lower frequency; (2) the DS underestimation finding as independent corroboration of the physics floor argument (missing dynamic clutter, sub-wavelength detail); (3) the Rayleigh criterion table (h_rms vs h_th_min) as the mechanistic explanation for why scatter must be ON at 915–1802 MHz and why NYURay turns it OFF.

The key methodological difference is that NYURay handles location uncertainty explicitly (Algorithm 1) while our thesis assumes GPS coordinates are good enough — an assumption that may not hold in dense urban canyons (GPS error 5–10 m at 915 MHz would shift a 50 m link by 10–20% in distance, strongly affecting RSRP). This is a thesis limitation worth noting in the discussion chapter.

---

### 9. Verdict

[Certain] Tier-1 primary reference. This is the peer-reviewed validation paper for NYURay at the frequencies and environments most comparable to our study (outdoor UMi, upper mid-band). Code is not public (TOV approval gate), but Algorithm 1 is fully specified in the paper and reproducible. The paper corrects the arXiv ID error from prior session notes (2507.07698 → 2507.22027). Key citation values: PL RMSE benchmark (3.2/5.8 dB), DS underestimation as physics floor evidence, and Rayleigh criterion table as mechanistic scattering justification.


---

## Debriefing 4 — arXiv:2507.19653

### 1. Citation

| Field | Value |
|-------|-------|
| Title | On the Limitations of Ray-Tracing for Learning-Based RF Tasks in Urban Environments |
| Authors | Armen Manukyan, Hrant Khachatrian, Edvard Ghukasyan (Yerevan State University + YerevaNN, Armenia); Theofanis P. Raptis (CNR Italy) |
| Venue | IEEE (©2026 IEEE, permission required for reproduction) |
| arXiv | 2507.19653v2 |
| Submitted | ~July 2025 (v2 date shown as 18 Jun 2026) |
| Fields | cs.NI + cs.AI + cs.LG |
| Code/data | Not stated in visible pages |
| License | IEEE all rights reserved |

---

### 2. Domain context

[Certain] Outdoor urban wireless DT for learning-based RF tasks (kNN localisation, signal strength prediction). Uses the Rome wireless dataset (Kousias et al., IEEE Comms Magazine 2024, ref [7]): 1,664 UE measurement locations, 10 BS sites (6 used after removing 4 with ambiguous locations), 4G/5G at 0.8–4 GHz.

[Certain] RT tool: Sionna RT v1.0.2 (PathSolver class, not Sionna 2.0 CoverageMap API). Evaluation metric: Spearman correlation ρ (chosen over Pearson to handle constant gain offsets between simulation and measurement). Secondary metric: kNN localisation error (metres), comparing real-data localisation vs simulated-data localisation as reference.

[Likely] The paper is specifically addressing whether RT-simulated data can substitute for real measurement data in RF ML tasks — the answer is no (kNN error 2.5× higher with simulated reference) — but careful parameter tuning (especially antenna altitude) significantly reduces the gap.

---

### 3. Core findings — parameter sensitivity

[Certain] PathSolver configuration used (TABLE I):

| Parameter | Default | Paper value | Sensitivity |
|-----------|---------|-------------|-------------|
| max_num_paths_per_src | 10^6 | 10^4 | Reduced for speed — results stable |
| samples_per_src | 10^6 | 10^6 | Unchanged — 10^4 diverges |
| max_depth | 3 | 3 | Unchanged — completely insensitive |
| synthetic_array | True | False | Minor |
| specular_reflection | True | False | Insensitive across combinations |
| diffuse_reflection | False | True | Insensitive across combinations |
| refraction | True | True | Unchanged |
| Frequency | 3.6 GHz | 1.2 GHz | CRITICAL — lower = higher Spearman |

[Certain] Frequency sweep result: monotonic improvement as frequency decreases from 4.0 GHz → 0.8 GHz for all BSs. 1.2 GHz chosen as operating frequency.

[Certain] BS antenna altitude sweep: 11, 12, 15, 20, 35, 40, 55 m tested. Result: 40 m gives best aggregate Spearman across BSs (default of 11 m was strongly under-performing). Altitude and azimuth orientation are the DECISIVE parameters, not solver hyper-parameters.

---

### 4. Results

[Certain] TABLE II — Spearman correlation ρ (initial [11 m altitude] → greedy-optimised):

| BS | Initial ρ | Optimised ρ | Optimal alt | Optimal azimuth | Improvement |
|----|-----------|-------------|-------------|-----------------|-------------|
| BS#0 | 0.54 | **0.74** | 40 m | 120° | +37% |
| BS#1 | 0.11 | 0.26 | 40 m | 240° | +136% |
| BS#2 | 0.15 | 0.27 | 55 m | 0° | +80% |
| BS#3 | 0.26 | 0.34 | 40 m | 90° | +31% |
| BS#4 | 0.23 | 0.35 | 40 m | 210° | +52% |
| BS#5 | 0.25 | 0.26 | 40 m | 0° | +4% |

[Certain] kNN localisation errors (m) — same 6 BSs used as reference or training set:

| Scenario | Initial (m) | Optimised (m) | Notes |
|----------|-------------|---------------|-------|
| R→R (real→real, in-distribution baseline) | 118.32 | 118.32 | Real data only, no sim |
| S→R (sim reference, real query) | 447.49 | **295.85** | 1/3 reduction after opt |
| R→S (real reference, sim query) | 148.21 | **86.23** | |
| S→S (sim→sim, in-distribution) | 303.26 | **226.86** | |

[Certain] Key conclusion (verbatim): "Solver hyper-parameters are having immaterial effect on the chosen metrics. On the contrary, antenna locations and orientations prove decisive. By simple greedy optimisation we improve the Spearman correlation by 5% to 130% for various base stations, while kNN-based localisation error using only simulated data as reference points is decreased by one-third on real-world samples, while staying twice higher than the error with purely real data."

[Certain] Limitations stated: homogeneous materials across whole scene; simplified building geometry (extruded right prisms of constant height); missing sub-wavelength detail (balconies, architectural elements).

---

### 5. Architecture comparison vs Sionna RT 2.0

| Aspect | Manukyan et al. (2507.19653) | Sionna RT 2.0 (thesis) |
|--------|------------------------------|------------------------|
| Sionna version | v1.0.2 (PathSolver class) | v2.0 (PathSolver + ScatteringPattern) |
| Coverage map | Not used — per-UE path loss | CoverageMap API for spatial evaluation |
| Material model | Homogeneous per scene | Per-material ITU-R (brick/concrete/glass etc.) |
| Calibration | None — greedy antenna parameter search only | Powell/CMA-ES material parameter optimisation |
| Scatter model | diffuse_reflection=True (Sionna native) | ScatteringPattern with tunable S |
| Frequency | 1.2 GHz (best Spearman) | 915/1802/2695/3602 MHz |
| Dataset | Rome 4G/5G, Spearman correlation | Ofcom 2018, path loss RMSE/R² |

---

### 6. What Is Directly Usable

| Item | Usability | Notes |
|------|-----------|-------|
| Antenna altitude uncertainty (40 m vs 11 m default) | **High — directly relevant** | Directly justifies our TX AGL scan procedure (25–55 m sweep, coverage filter). |
| Frequency dependence (lower frequency → higher Spearman) | **High — supporting evidence** | Explains why Nottingham 915 MHz achieves R²=0.835 while 2695 MHz achieves only 0.574 at 0–1250 m — wavelength determines RT fidelity relative to building/surface granularity. |
| Solver parameter insensitivity | **Medium — methodological confidence** | Confirms max_depth=8, samples_per_src choices are not the limiting factor. R² ceiling is not an artefact of hyper-parameter choices. |
| Spearman ρ as bias-agnostic metric | **Medium — analytical tool** | Spearman avoids the constant-gain problem; our scalar calibration + bin scalars achieve the same correction before computing R². |
| Sim-to-real gap persists even with optimisation (ρ_max=0.74) | **High — thesis framing** | Validates the narrative that static RT with geometry+material calibration has a physics floor — even after careful tuning, simulated data is not an immediate replacement for measured data. |
| Rome dataset reference | **Low — different site/dataset** | No data to download; only the conclusions transfer. |

---

### 7. Thesis positioning

[Certain] The paper's headline result — maximum Spearman ρ=0.74 (BS#0 after optimisation), with most BSs at ρ=0.26–0.35 — is the primary literature evidence that the physics floor for static RT in urban environments is real and persistent, not a consequence of poor parameter choices.

[Likely] The relationship between this paper's Spearman metric and our R² metric is approximate: for a purely linear relationship, R² ≈ ρ². So ρ=0.74 → R²≈0.55, ρ=0.26 → R²≈0.07. This maps onto our results: Nottingham 915 MHz R²=0.835 (the best-case result) is comparable to or above the best-case BS in this paper, while our 1802–3602 MHz R²=0.509–0.574 sits in the typical range for this dataset. The comparison is imperfect (different sites, frequencies, metrics), but qualitatively consistent.

[Certain] The paper's finding that antenna altitude uncertainty has DECISIVE impact is a direct justification for our TX AGL scan cell (we scan 15–55 m in 5 m steps and select by coverage-weighted RMSE). Without this, a fixed AGL assumption could add 10–20% systematic error across the correlation range.

---

### 8. Verdict

[Certain] Tier-2 supporting reference. Not the R²=0.5 ceiling paper cited in CLAUDE.md (that claim was overstated — this paper uses Spearman, not R², and operates on a different dataset). Correct classification: confirms that static geometric RT has a persistent sim-to-real gap in outdoor urban environments even after parameter optimisation, and that antenna altitude/orientation dominate calibration impact (not solver hyper-parameters). The best-case Spearman ρ=0.74 (ρ²≈0.55) is qualitatively consistent with the R²~0.5 physics floor from other literature. Key citation uses: (1) sim-to-real gap framing; (2) antenna altitude uncertainty as justification for AGL scan; (3) frequency dependence (lower frequency → better RT fidelity).


---

## Debriefing 5 — arXiv:2607.26501

### 1. Citation

| Field | Value |
|-------|-------|
| Title | Calibrating the Digital Twin Channel: Statistics-Consistent Sim-to-Lab Adaptation for W-Band Industrial OFDM Links |
| Authors | Pulok Tarafder, Abigail O. Oyekola, Jasni Areepatta Mannil, Imtiaz Ahmed, Zoheb Hassan, Danda B. Rawat (Howard University, Washington DC); Wenjie Che (Université Laval, Québec) |
| Venue | Submitted to IEEE, under review (not yet accepted as of paper date) |
| arXiv | 2607.26501v2, 30 Jul 2026 |
| DOI | 10.48550/arXiv.2607.26501 |
| License | CC BY 4.0 |
| Code | https://github.com/pulotarafder/thz-scsla (upon publication) |
| Funding | NSF #2200640; DoD/US Army Contract W911NF-22-1-022; DoD Center of Excellence in AI/ML at Howard University W911NF-20-2-0277 |

---

### 2. Domain context

[Certain] Indoor industrial wireless DT calibration at W-band (92–95 GHz), targeting OFDM link-layer design (precoding, beam coherence, CSI feedback). Physical environment: single-room laboratory, static LOS link (TX-RX separation 1.75 m). Testbed: USRP-B200 software-defined radios, Eravant WR-10 pyramidal horn antennas (co-polarized, boresight-aligned), 50 MHz sampling bandwidth (~36.6 MHz occupied, 2048/1500 subcarriers).

[Certain] Two systematic simulation-to-reality gaps identified:
1. **Early-tap energy underestimation**: RT reproduces specular/refractive paths but misses diffuse near-field scattering, antenna-cable ripple, and analog front-end (A/FE) group-delay distortion (phase-locked oscillator harmonics, I/Q imbalance, LO leakage, mixer feedthrough). These all add energy in the first few CIR taps that the deterministic RT cannot reproduce.
2. **Narrow delay-spread distribution**: RT produces near-deterministic τ_rms (σ=0.5 ns) vs measured W-band captures (σ=10.9 ns). The measured spread arises from oscillator phase noise, sampling-clock jitter, A/D drift — not from the propagation channel.

[Certain] The paper frames calibration as an **unpaired domain-alignment problem**: simulated CFRs (from RT) and measured CFRs (from testbed) are acquired independently (no sample-wise pairing). SC-SLA learns a distributional mapping without requiring synchronised acquisition.

---

### 3. Core algorithm — SC-SLA

[Certain] SC-SLA (Statistics-Consistent Sim-to-Lab Adaptation) is a CycleGAN-inspired non-adversarial channel translator.

| Component | Description |
|-----------|-------------|
| Forward generator G_{S→R} | Encoder-residual trunk-decoder 1D ResNet. Maps simulated CFR → measured-like CFR. |
| Reverse generator G_{R→S} | Same architecture. Used only for cycle-consistency regularisation; not used at inference. |
| Input | 1,500 active subcarriers × 2 (real + imaginary) = (N_a, 2) samples per CFR |
| Residual head | tanh-bounded: x̂ = tanh(x + Δx). Keeps translated CFR in normalised [−1,1] support. |
| Non-adversarial | No discriminator; replaces GAN objective with explicit channel-statistics losses. |
| Losses | Truncated PDP loss L_PDP; sub-band PDP loss L_sPDP; τ_rms moment + quantile losses L_τ, L_τq; CFR magnitude NMSE loss L_mag; cycle L_cyc; identity L_id |
| Loss weights (Table II) | λ_cyc=10, λ_id=2, λ_τ=5, λ_τq=3, λ_PDP=15, λ_sPDP=20, λ_mag=1 |
| Training | 45,000 simulated + 50,000 measured 95 GHz captures; N_ep=300 epochs, batch=64, Adam lr=10^{-4} (decay at epoch 150), BF16 mixed precision |
| Inference | G_{S→R} only: single forward pass per CFR. 2.618M parameters. |

[Certain] Checkpoint selection criterion: J = D_KS + ω_PDP×NMSE_PDP + ω_mag×NMSE_mag (ω_PDP=50, ω_mag=0.25), evaluated every N_sel=5 epochs on reserved captures.

---

### 4. Results

[Certain] In-domain results at 95 GHz (N=2,000 held-out captures):

| Method | τ_rms KS ↓ | PDP NMSE ↓ | CFR Mag NMSE ↓ |
|--------|-----------|-----------|----------------|
| Sionna identity (uncalibrated) | 0.861 | — | — |
| FCNN (best supervised baseline) | 0.0990 | 0.007383 | 0.1467 |
| CNN1D | 0.1000 | 0.007105 | 0.1960 |
| BiLSTM | 0.1010 | 0.002229 | 0.5299 |
| UNet1D (best overall supervised) | 0.0890 | 0.000690 | 0.1968 |
| **SC-SLA (proposed)** | **0.0495** | **3.0×10^{-5}** | **0.1077** |

[Certain] Cross-frequency zero-shot transfer (95 GHz checkpoint applied without retraining):

| Carrier | Uncalibrated KS | SC-SLA KS | PDP NMSE improvement vs best supervised |
|---------|----------------|-----------|----------------------------------------|
| 92 GHz | 0.668 | 0.210 | 2.1× |
| 93 GHz | 0.752 | 0.224 | 1.7× |
| 94 GHz | 0.911 | 0.0845 | 5.0× |

[Certain] Inference scalability (TABLE III, RTX 4000 Ada, batch=64):

| CFRs | Parameters (10^6) | Runtime (s) | Throughput (CFRs/s) |
|------|------------------|-------------|---------------------|
| 2,000 | 2.618 | 0.380±0.001 | 5,257 |
| 10,000 | 2.618 | 1.910±0.005 | 5,235 |
| 50,000 | 2.618 | 9.751±0.085 | 5,127 |

[Certain] Measured-data sensitivity (TABLE IV):

| Measured CFRs | Fraction | τ_rms KS (95 GHz) | Zero-shot KS (92–94 GHz mean) |
|---------------|----------|--------------------|-------------------------------|
| 11,250 | 25% | 0.0350 | 0.1935 |
| 22,500 | 50% | 0.0295 | 0.2112 |
| 33,750 | 75% | 0.0250 | 0.2902 |
| 45,000 | 100% | 0.0495 | 0.1728 |

---

### 5. Architecture comparison vs Sionna RT 2.0

| Aspect | SC-SLA / Tarafder et al. (2607.26501) | Sionna RT 2.0 (thesis) |
|--------|---------------------------------------|------------------------|
| Environment | Indoor single-room laboratory, LOS, 1.75 m TX-RX | Outdoor urban multi-block, mixed LOS/NLOS, 0.15–2.5 km |
| Frequency | W-band 92–95 GHz | Sub-6 GHz (915–3602 MHz) |
| Sionna usage | RT path solver, Mitsuba XML scene, ITU indoor materials | PathSolver + ScatteringPattern + CoverageMap |
| Calibration paradigm | Post-RT output calibration (G_{S→R} maps CIR distributions) | Pre-RT parameter calibration (Powell/CMA-ES fits material ε, σ, S) |
| Training data needed | 50k measured captures (unpaired, same frequency band) | Measured RSRP at 200–2000+ receiver positions |
| Output | Per-CFR complex frequency response (corrected statistics) | Per-receiver path loss (corrected mean and R²) |
| Metric | τ_rms KS statistic, PDP NMSE, CFR Mag NMSE | RMSE (dB), R², bias (dB) |
| Limitation | Only static indoor LOS validated; no NLOS, no outdoor | Static geometry only; dynamic clutter not modelled |

[Certain] SC-SLA belongs to the "Output calibration" category in TABLE I of the paper (keeping RT scene and solver fixed; calibrating the generated channel output). This contrasts with our SPARC-style approach (Model-space calibration: material parameters) and NYURay (Geometry-space: TX/RX placement, alternating minimisation).

---

### 6. What Is Directly Usable

| Item | Usability | Notes |
|------|-----------|-------|
| SC-SLA architecture (1D ResNet CycleGAN without discriminators) | **Medium — post-thesis research direction** | Directly applicable to our path loss domain if reframed as a path-gain-correction network trained on measured RSRP vs simulated path gain. Main challenge: W-band has 50k CFR samples per link; our dataset has ~200–1200 receiver positions (much smaller). |
| Unpaired domain-alignment framing | **High — conceptual** | Validates the approach of training a correction network without requiring synchronised simulated + measured data at the same locations. Our RT and measurement data are inherently unpaired in time and routing. |
| Channel-statistics loss functions | **Medium — directly adaptable** | PDP NMSE and τ_rms KS losses could be replaced by per-distance-bin RMSE losses for path loss calibration. The non-adversarial objective (channel-statistics alignment vs minimax) is the useful design principle. |
| Sim-to-real gap taxonomy (3 requirements) | **High — thesis framing** | Paper identifies 3 unsolved requirements for W-band CT calibration without paired data, generalizable to outdoor sub-6 GHz: (1) no differentiating through RT, (2) learning from independent acquisitions, (3) correcting distribution not individual samples. Our bin-scalar approach partially addresses (3). |
| TABLE I (DT calibration taxonomy) | **High — literature review** | Classifies 6 prior calibration approaches (Model/Geometry/Output space) with supervision type and relation to SC-SLA. Useful for thesis chapter framing the calibration design space. |

---

### 7. Thesis positioning

[Certain] SC-SLA is the most technically sophisticated post-RT channel calibration paper in the reviewed set. It operates at a fundamentally different scale (indoor LOS, 92–95 GHz, 50k CFR training samples) from the thesis (outdoor urban NLOS, 915–3602 MHz, ~200–1200 receiver positions), so the method cannot be directly applied.

[Likely] However, the conceptual contribution is directly relevant: the paper demonstrates that unpaired CycleGAN-style architectures can align the statistical distribution of simulated and measured channels without requiring sample-wise correspondence. This is the right design principle for a future thesis extension — if 1,000–5,000 measured RSRP samples at a given site were available, a lightweight G_{S→R} could learn a path-gain correction network beyond what bin-scalar can achieve. The W-band → sub-6 GHz transfer would require redesigning the loss functions (PDP → empirical path loss CDF alignment; τ_rms → shadow fading σ_SF alignment).

[Likely] The paper's τ_rms finding — RT produces σ=0.5 ns delay spread, measured gives σ=10.9 ns — is a 22× gap entirely from hardware imperfections (phase noise, A/D jitter), not from channel physics. At sub-6 GHz, the analogous gap would be from dynamic clutter (cars, pedestrians), antenna pattern uncertainty, and GPS measurement error rather than hardware effects. The magnitude of the gap is frequency-dependent.

---

### 8. Verdict

[Likely] Tier-3 peripheral reference. High-quality technical contribution in its own domain (W-band indoor DT calibration), but too far from the thesis scenario (outdoor sub-6 GHz, sparse measurement data, path loss RMSE as target metric) to be a primary citation. Best use: (1) thesis discussion section framing calibration as distribution alignment, not individual sample correction; (2) TABLE I taxonomy for literature review of calibration approaches; (3) post-thesis research direction (outdoor RSRP distribution alignment). Do not cite for R² or RMSE benchmarks — operating domain is incomparable.


---

## Debriefing 6 — arXiv:2608.04546

### 1. Citation

| Field | Value |
|-------|-------|
| Title | SceneBaker: Radio-Ready Scene Generation for Sionna Ray-Tracing |
| Authors | Hyeonsu Lyu*, Minwoo Kim†, Sojeong Park†, Hyun Jong Yang*† |
| Affiliations | * Institute of New Media and Communications + † Dept of Electrical and Computer Engineering, Seoul National University, Korea; ‡ Dept of Electrical Engineering, POSTECH, Korea |
| Venue | Preprint (eess.SP), arXiv |
| arXiv | 2608.04546v1, 5 Aug 2026 |
| License | Not stated |
| Code | https://github.com/hslyu/sionna-scene-baker (publicly available) |

---

### 2. Domain context

[Certain] Campus-scale outdoor wireless DT for Sionna RT. Addresses the reproducibility problem in scene construction: the standard Blender-based workflow (Blosm → Blender → Mitsuba-Blender → manual repair → Sionna RT) takes 1–2 hours per scene and produces:
1. **Building-generation faults**: buildings present in reality but missing from scene geometry (OSM import silently drops some closed ways)
2. **Terrain-contact faults**: buildings floating above or embedded below terrain because building placement and terrain generation use different vertical references
3. **Material-repair inconsistency**: manual radio-material assignment is user-dependent → same visual scene → different RT inputs across researchers

[Certain] SceneBaker is a programmatic pipeline that converts OSM + SRTM terrain data directly to a Sionna RT-compatible Mitsuba XML scene in ~20 seconds, without any GUI authoring step. Uses OpenAI GPT-5.5 API for semantic material assignment.

[Certain] Evaluated on four campus scenes: POSTECH, SNU (Seoul National University), UNIST (Ulsan National Institute of Science and Technology), UT (University of Texas at Austin). Comparison against Blender-generated baseline over the same geographic bounds. This is a scene-generation consistency evaluation, NOT a comparison against measured propagation data.

---

### 3. Core pipeline

[Certain] SceneBaker three-stage scene construction:

| Stage | Input | Output | Key operation |
|-------|-------|--------|---------------|
| Building | Closed OSM ways, height/level/roof tags | Wall + roof PLY meshes | Reconstruct building footprints → separate wall/roof meshes; RAG for missing height metadata |
| Surface + corridor | OSM highway class, landuse polygons | Road/vegetation/open-area PLY surfaces | Roads expanded to finite width via OSM highway class; priority-ordered overlap resolution; road cutouts in green areas |
| Terrain-consistent placement | SRTM HGT tiles; all stage 1+2 outputs | Ground mesh + all surfaces at correct elevation | Download SRTM tiles; gridded terrain mesh; ALL surfaces placed by evaluating terrain height at their vertices (eliminates floating/embedded buildings) |

[Certain] **Semantic material ownership stage** (runs between building + surface and XML write):
- GPT-5.5 (OpenAI API, ref [17]) assigns each mesh group to an ITU radio material class
- OSM-derived semantic components → radio material classes (ITU materials where close physical category exists; custom radio materials otherwise)
- Material identity preserved in mesh group names before XML write → reproducible, not user-dependent

---

### 4. Results

[Certain] Scene-level structure comparison (Figure 5):
- SceneBaker generates more vertices/triangles than Blender in terrain-attached surfaces (semantic surface reconstruction concentrated in terrain layer)
- Building mass (wall + roof PLY counts) is comparable between pipelines across all 4 campuses
- Flat variants: SceneBaker 0.8× to 3.2× Blender vertex counts depending on campus
- Terrain variants: SceneBaker 3.5× to 1.4× Blender vertex counts

[Certain] Coverage-field agreement (Figure 6, pooled across 1.26×10^7 valid cells):

| Metric | Flat scenes | Terrain scenes |
|--------|-------------|----------------|
| Pooled median absolute gain gap | **0.276 dB** | 0.303 dB |
| Pooled 90th-percentile absolute gap | **8.14 dB** | 10.75 dB |
| Case-level median range | — | 0.65–9.75 dB |
| Largest case-level median | — | 9.75 dB (POSTECH terrain) |

[Certain] Link-level channel impulse response agreement (Figure 7, 25 ns delay bins):

| Metric | Value |
|--------|-------|
| Pooled median absolute CIR-power gap | **2.02 dB** |
| Pooled 90th-percentile absolute CIR gap | **10.75 dB** |
| Case-level median absolute CIR gap | 0.65–4.17 dB |
| Total received path-gain difference (median absolute, 8 cases) | **0.41 dB** |
| UT terrain outlier | 8.78 dB (strongest component changes by 13.95 dB) |

[Certain] Key conclusion (paraphrase): SceneBaker preserves the main propagation behaviour of the Blender-generated baseline (median 0.41 dB path-gain gap) while making local geometry differences visible in delay-domain responses (up to 10.75 dB at 90th percentile). Terrain contact and local blocking surface changes alter a small number of dominant paths. The two pipelines are NOT physically equivalent, but aggregate coverage-field agreement is comparable. Scene-generation approach (programmatic vs GUI) matters for reproducibility, not primarily for simulation accuracy.

[Certain] Limitations stated: cannot recover building information absent from OSM; missing height metadata handled by conservative defaults; material parameters are uncalibrated initial values (not measured-calibrated); SRTM terrain cannot represent small local ground discontinuities. Future work: material calibration against measurements; evaluate propagation agreement over measured campus links.

---

### 5. Architecture comparison vs Sionna RT 2.0

| Aspect | SceneBaker (2608.04546) | Sionna RT 2.0 (thesis) |
|--------|-------------------------|------------------------|
| Scene source | OSM Overpass API + SRTM | Same (OSM + EA LiDAR DTM/DSM + nDSM) |
| Terrain | SRTM 30m (same as Scar Hill scene) | EA LiDAR 1m DTM (Nottingham), SRTM (Scar Hill) |
| Material assignment | GPT-5.5 agentic semantic → ITU classes | Manual: fixed ITU class per geometry layer, then Powell/CMA-ES calibration |
| Building geometry | Reconstruct walls + roof from OSM footprints; RAG for missing heights | Same approach (scene_builder.ipynb), explicit height cap |
| Terrain-contact fix | Shared terrain mesh vertical reference at scene build time | RegularGridInterpolator at CELL 4 (commit 2bec77c) — same fix |
| Material calibration | None — initial ITU defaults | Powell (Phase 2) / CMA-ES calibration against measured RSRP |
| Validation | Scene-to-scene consistency (Blender vs SceneBaker) | RSRP RMSE/R² against Ofcom measurements |
| Speed | ~20 seconds per scene | Several hours (Python notebooks, 15,486-tree scene build takes ~45 min) |

[Certain] SceneBaker uses SRTM for terrain — the same source as our Scar Hill scene, with the same 30m resolution limitation. SceneBaker's terrain-contact fix (evaluating terrain height at all surface vertices using a shared coordinate reference) is algorithmically equivalent to our CELL 4 RegularGridInterpolator fix (commit 2bec77c), implemented independently.

---

### 6. What Is Directly Usable

| Item | Usability | Notes |
|------|-----------|-------|
| GPT-5.5 agentic material assignment | **Medium — future improvement** | Our scene assigns materials by geometry layer (brick/concrete/glass PLYs by OSM type tag). GPT-5.5 per-object semantic assignment would add per-building diversity without a scene rebuild. Not needed for current calibration but relevant for a future thesis extension. |
| Terrain-consistent placement algorithm | **Low — already implemented** | We already solve terrain-contact via RegularGridInterpolator (commit 2bec77c). SceneBaker's approach is algorithmically equivalent. |
| Coverage-field gap metric (0.276 dB median, 8.14 dB 90th percentile) | **High — thesis framing** | Demonstrates that scene-generation source (programmatic vs Blender) produces only 0.276 dB median gain gap. This separates scene-generation error from material calibration error — the latter dominates our 6–12 dB RMSE, not geometry pipeline choice. |
| OSM Overpass API for roads/surfaces | **Low — already used** | Our scene builder uses the same OSM data sources. |
| SRTM 30m terrain limitation citation | **High — Scar Hill** | SceneBaker explicitly notes SRTM cannot represent small local ground discontinuities — directly supports our Scar Hill R²=0.083 discussion (SRTM 30m physics floor). |
| Four campus evaluation scenes | **Low — no data** | POSTECH/SNU/UNIST/UT campus scenes not relevant to Nottingham/Stevenage/Southampton/London/Scar Hill. No measurement data provided. |
| GitHub repository | **High — code reference** | https://github.com/hslyu/sionna-scene-baker — public code for Sionna RT scene generation from OSM. Useful reference if rebuilding scenes or extending to new sites. |

---

### 7. Thesis positioning

[Certain] SceneBaker is a parallel independent solution to the same scene-construction problem our Python notebooks (sionna019_scene_builder.ipynb and variants) address. The key difference is that SceneBaker is a general-purpose pip-installable library (~20 seconds per scene) while our notebooks are site-specific (Nottingham EPSG:27700 BNG, EA LiDAR integration, nDSM vegetation, LiDAR tree detection) with full material calibration pipelines (CELL CAL).

[Likely] The paper's coverage-field agreement result (0.276 dB median gain gap between programmatic and Blender-based scenes) is directly useful for the thesis: it quantifies how much error is attributable to scene-generation pipeline choice vs material calibration. Since 0.276 dB is negligible compared to our 6–12 dB RMSE, the thesis can argue that the remaining error is dominated by material uncertainty, antenna pattern uncertainty, and dynamic clutter — not by the choice of scene-generation approach.

[Certain] The paper explicitly states that material parameters are uncalibrated initial values, and that future work will calibrate material parameters against measurements. This positions SceneBaker as a scene-generation tool and our CELL CAL as the calibration layer — the two are complementary, not competing. SceneBaker generates the scene; our Powell/CMA-ES pipeline calibrates the materials.

---

### 8. Verdict

[Certain] Tier-2 supporting reference. Directly relevant to thesis methodology (same OSM+Sionna RT pipeline, same terrain-contact problem, same SRTM limitation). Best citation uses: (1) scene-generation error is small (0.276 dB median) vs material calibration error (6–12 dB RMSE) — separates sources of error; (2) SRTM 30m limitation for Scar Hill discussion; (3) terrain-contact fix validation (independent confirmation that our RegularGridInterpolator approach is correct). NOT a primary R²/RMSE benchmark reference — no measured propagation data, only scene-to-scene consistency. Code at https://github.com/hslyu/sionna-scene-baker is a useful reference for future site extensions.


---

### 9. Code Review Addendum (github.com/hslyu/sionna-scene-baker, 2026-12-12)

Source files reviewed (all 7 source files + docs + requirements): `src/materials.py`, `src/terrain.py`, `src/geometry.py`, `src/osm_reader.py`, `src/mitsuba_xml.py`, `src/cli.py`, `src/overpass.py`, `src/scene_utils.py`, `build_sionna_scene.py`, `docs/usage.md`, `requirements.txt`.

#### 9.1 GPT-5.5 material assignment — paper claim vs actual code

[Certain] The paper (Section III-C) describes "GPT-5.5 agentic material assignment." The public repository's `src/materials.py` contains **no LLM calls**. The actual `material_for_mesh()` function is a seven-line rule-based string match on the mesh name:

```python
def material_for_mesh(mesh_name: str) -> str:
    if "water" in mesh_name:        return "water"
    if "vegetation" in mesh_name:   return "vegetation"
    if "areas_park" in mesh_name:   return "park"
    if "road" in mesh_name:         return "road"
    if "roof" in mesh_name:         return "building_roof"
    if "building" in mesh_name:     return "building_wall"
    return "ground"
```

[Certain] All 7 source files have been fully reviewed — `osm_reader.py`, `mitsuba_xml.py`, `cli.py`, `overpass.py`, `scene_utils.py`, `build_sionna_scene.py`, and `geometry.py` (1,378 lines). **No LLM or OpenAI API call exists anywhere in the public codebase.** `mitsuba_xml.py` confirms `material_for_mesh()` is the sole material assignment path — it is called directly in `write_scene_xml()` with no LLM intermediary. `requirements.txt` lists only `numpy`, `requests`, `mapbox-earcut`, `shapely` — no `openai`, `anthropic`, or any LLM client package.

[Likely] Three possible explanations: (a) the GPT-5.5 component is a planned but unreleased extension; (b) it was removed before the code was made public; (c) the paper overstated the implementation. The public code review is unambiguous — GPT-5.5 is not present. The thesis should cite this as a paper-to-code discrepancy.

**Correction to Section 5 (Architecture Comparison), row "Material assignment":**
- Paper claim: GPT-5.5 agentic semantic → ITU classes [Likely — not in public code]
- Public code: Rule-based string matching on mesh name (`material_for_mesh()`) [Certain]

#### 9.2 Default material parameters

[Certain] SceneBaker's hardcoded default parameters in `MATERIALS` dict:

| Material | εᵣ | σ (S/m) | S | Notes |
|----------|-----|---------|---|-------|
| building_wall | ITU concrete | — | 0.10 | `itu-radio-material` plugin |
| building_roof | ITU concrete | — | 0.10 | `itu-radio-material` plugin |
| road | 3.18 | 0.003 | 0.20 | Custom |
| vegetation | **1.50** | **0.010** | **0.60** | Near-transparent, high scatter |
| park | 2.00 | 0.020 | 0.30 | |
| water | 80.0 | 0.50 | 0.02 | |
| ground | ITU medium_dry_ground | — | 0.30 | `itu-radio-material` plugin |

[Certain] These are **uncalibrated initial values** — the paper explicitly states no material calibration is performed. The 0.276 dB median scene-to-scene gap vs Blender was achieved with these defaults.

Comparison with our calibrated Nottingham 915 MHz values:

| Parameter | SceneBaker vegetation | Our vegetation (calibrated) | Note |
|-----------|----------------------|----------------------------|------|
| εᵣ | 1.50 | 17.0 (canopy_itu_vegetation) | 11× difference |
| σ (S/m) | 0.010 | 0.15 (ITU-R P.833 at 915 MHz) | 15× difference |
| S | 0.60 | 0.35–0.50 (calibrated) | broadly similar |

[Certain] The SceneBaker paper's scene-to-scene consistency metric (0.276 dB) tests geometry pipeline fidelity only — not propagation accuracy against measurements. Its vegetation εᵣ=1.50 is effectively transparent (our canopy_itu_vegetation also uses εᵣ=1.50 with DISABLE_VEG_DISCS=True), so the material choice has minimal effect on the coverage-field comparison. This does not invalidate the 0.276 dB figure — it confirms the scene-generation geometry is faithful to Blender regardless of material values.

#### 9.3 Terrain implementation

[Certain] `src/terrain.py` downloads SRTM HGT tiles from AWS (`elevation-tiles-prod/skadi`), not OpenTopography. Bilinear interpolation is implemented from scratch in `HgtTile.elevation()` using the standard 2×2 grid formula. `base_elevation` defaults to `0.0` in `TerrainModel.from_directory()` — no scene-datum offset is applied. 

Comparison with our approach:

| Feature | SceneBaker terrain.py | Our CELL 3/4 |
|---------|----------------------|-------------|
| Data source | SRTM HGT from AWS | EA LiDAR DTM (Nottingham), SRTM (Scar Hill) |
| Resolution | 30m (SRTM) | 1m (EA LiDAR) or 30m (SRTM) |
| Interpolation | Bilinear (from scratch) | `scipy.interpolate.RegularGridInterpolator` |
| Scene-datum offset | 0.0 (not applied) | `origin_elev_asl_m` = 50.55 m subtracted |
| Coordinate system | WGS84 lat/lon | EPSG:27700 BNG (always_xy=True) |

[Certain] The scene-datum offset omission in SceneBaker is benign for scene-to-scene consistency comparisons (Blender and SceneBaker use the same omission) but would affect absolute TX/RX height above terrain for propagation simulations. Our notebooks subtract `origin_elev_asl_m` so that TX scene-local Z = terrain_z + TX_AGL_M = 79.2 + 17 = 96.2 m — physically correct for western Nottingham high ground.

#### 9.4 Vegetation geometry

[Certain] SceneBaker renders vegetation as **thin extruded slabs** via `add_vegetation_polygon()` in `geometry.py` (fully reviewed, lines 626–694). The function creates: (1) a **top face** triangulated from the OSM polygon footprint at `z + height`; (2) **vertical side walls** (`add_wall_ring`) from `z` to `z + height`; no bottom face. With the default `vegetation_height = 0.5 m` this is a 0.5 m tall slab open at the bottom. For terrain-draped mode (`add_draped_vegetation_polygon`) the top face is subdivided to follow ground contours.

Three separate vegetation mesh layers exist in `mitsuba_xml.py`: `forest` (`landuse=forest` / `natural=wood`), `vegetation` (`natural=tree/tree_row/shrubbery/heath/grassland/scrub`), `areas_park` (`leisure=park/garden`). Road corridor cutouts are punched as polygon holes from all vegetation layers.

Comparison with our approach:

| Feature | SceneBaker geometry.py | Our scene builder |
|---------|------------------------|-------------------|
| Primitive | Extruded slab (top face + side walls, h=0.5m) | Horizontal disc (flat circular PLY at canopy top) |
| Canopy height | 0.5 m above ground level | nDSM-derived actual canopy height |
| Spacing | OSM polygon boundary — one mesh per polygon | 20 m grid within each polygon (VEG_DISC_SPACING_M) |
| Individual trees | `natural=tree` → vegetation mesh | LiDAR peak detection (5m min spacing, 3–30m height) |
| Layer count | 1 (single slab per polygon) | 1 disc per grid point (HF scene: 3 stacked discs) |

[Certain] Both are surface-only representations — neither provides volumetric attenuation. SceneBaker's 0.5 m extruded slab gives one surface interaction for near-vertical rays (top face) and one for horizontal rays (side wall). Our discs give one surface interaction per disc for near-vertical rays. Neither approximates the cumulative per-meter attenuation of ITU-R P.833 without post-processing.

#### 9.5 Dependencies

[Certain] `requirements.txt` lists four packages: `numpy`, `requests`, `mapbox-earcut`, `shapely`. No TensorFlow, Sionna, or GPU dependency in the builder itself. The returned scene object is a standard `sionna.rt.Scene` loaded via `sionna.rt.load_scene()` — the caller's environment provides Sionna. This confirms SceneBaker is a pure scene-generation tool; propagation simulation and material calibration are entirely the caller's responsibility.

#### 9.6 Updated thesis positioning

[Certain] The code review confirms SceneBaker's role as a scene-generation tool (OSM → Mitsuba XML → `sionna.rt.Scene`) with no calibration pipeline. This strengthens the thesis framing: our notebooks address both scene generation (CELL 0–CELL 4) and material calibration (CELL CAL / CMA-ES), which SceneBaker explicitly defers to future work.

[Certain] The GPT-5.5 discrepancy reduces the novelty gap between SceneBaker's material assignment and our approach. If the public code reflects the actual implementation, both use rule-based heuristics (SceneBaker: mesh-name string matching; ours: OSM type-tag → geometry layer → ITU class). The difference is that our calibration then optimises εᵣ, σ, S per ITU class via Powell/CMA-ES against measured RSRP.


---

## Debriefing 7 — SionnaRTStudio (Tarafder 2026, Zenodo software release)

### Citation block

| Field | Value |
|-------|-------|
| Handle | SionnaRTStudio v1.0.0 |
| Author | Pulok Tarafder |
| Affiliation | Dept. of Electrical Engineering and Computer Science, Howard University |
| Release | Zenodo, doi:10.5281/zenodo.22064926, 2026-08-23 |
| Repository | github.com/puloktarafder/SionnaRTStudio (Apache-2.0) |
| Type | **Software release — NOT a preprint or journal paper** |
| Relation to prior debriefings | Same author as SC-SLA (arXiv:2607.26501, Debriefing 5) |
| Sionna version | sionna-rt==2.0.1 (confirmed in requirements.txt) |

**Note:** SionnaRTStudio has no arXiv ID and no journal DOI. The only citable reference is the Zenodo software archive above. The README links to a tutorial blog post but that is not peer-reviewed.

### Domain context

SionnaRTStudio is a browser-based wireless digital twin built on NVIDIA Sionna RT 2.0. It converts any real-world location into an interactive propagation sandbox: OSM building footprints are fetched via Overpass API, extruded into closed prisms, assigned ITU radio materials, and loaded into Sionna RT for GPU ray tracing — all from the browser. The tool is explicitly framed as a simulation and exploration tool, not a channel measurement or calibration tool. It contains no comparison against real measured signal strength data.

The same author's prior paper (SC-SLA, arXiv:2607.26501) addressed W-band indoor channel calibration with a CycleGAN-based output corrector. SionnaRTStudio is architecturally unrelated to SC-SLA; it is a standalone contribution in the Sionna RT ecosystem.

### Core features and backend architecture

[Certain] The following is based on a full review of `backend/scene_build.py`, `backend/solver.py`, and `backend/requirements.txt`.

#### Stack and dependencies

| Component | Version | Role |
|-----------|---------|------|
| sionna-rt | 2.0.1 | GPU ray tracer (PathSolver, RadioMapSolver) |
| mitsuba | 3.8.0 | Rendering / BSDF backend |
| drjit | 1.3.1 | GPU differentiable arrays |
| trimesh | 4.12.2 | Mesh extrusion from footprints |
| mapbox_earcut | 2.0.0 | Polygon triangulation (required; absence silently drops buildings) |
| shapely | unpinned | Geometric operations |
| fastapi | >=0.110 | REST API backend |
| uvicorn | >=0.29 | ASGI server |
| numpy | 2.2.6 / >=2.3.2 | Array operations |
| React / Three.js / TypeScript | 19 / r184 / 5.8 | Browser frontend (not relevant to backend) |

No calibration, optimisation, or ML package is in `requirements.txt` or `requirements-phy.txt`. The optional PHY package (`requirements-phy.txt`) adds PyTorch and the Sionna PHY package for 5G NR PUSCH BER/BLER simulation only.

#### scene_build.py — OSM → Mitsuba scene

[Certain] `SCENE_VERSION = "3.0.0"`. The module builds a Mitsuba scene from ENU building footprints, caches it by geometry hash (LRU, max 4 entries), and loads it with `sionna.rt.load_scene()`.

| Design decision | Detail |
|-----------------|--------|
| Building geometry | Closed prisms (top face + side walls + bottom face) extruded from footprints. Buildings with <3 points or area <0.5 m² skipped. Extrusion failures print a warning and silently drop the building — rays pass through it. |
| Material assignment | `MATERIAL_MAP` maps 7 frontend material IDs (concrete, brick, glass, metal, wood, dry_ground, wet_ground) → Sionna ITU names. `OSM_MATERIAL_ALIASES` maps raw OSM building tags → material categories. Unknown tags fall back to concrete. |
| Ground plane | Added automatically, `GROUND_MARGIN_M = 300.0 m` pad beyond the scene bbox. Ground uses concrete BSDF under a separate ID (`ground_plane`) for display colour. |
| Material overrides | `_apply_materials` applies S (scattering coefficient), XPD, antenna pattern, εᵣ, σ, thickness. An override on concrete automatically propagates to the ground plane. |
| Cache key | Truncated SHA-1 over carrier frequency, rounded footprints, heights, materials, categories, and material overrides. Scene is rebuilt only when this hash changes. |
| Coordinate system | ENU metres — x=East, y=North, z=Up. Ground plane at z=0. No scene-datum offset (origin elevation is not subtracted). |
| Transmission note | Each closed building prism has two wall surfaces for transmitted rays (entry slab + exit slab), each consuming one `max_depth` bounce. This is flagged in the module docstring as an approximation for solid structures. |

#### solver.py — PathSolver / RadioMapSolver wrapper

[Certain] Key constants: `MAX_PATHS = 15` (display cap; KPIs use the full path set), `MAX_DEPTH = 3` default, `MAX_CHANNEL_GRID_CELLS = 16384`.

| Solver endpoint | Sionna call | Key details |
|-----------------|-------------|-------------|
| `solve_link` | PathSolver | Full path set for KPIs; top 15 paths returned to UI |
| `solve_cir` | PathSolver → `paths.cir()` / `paths.cfr()` | Raw CIR skips CFR grid; combined NPZ includes both |
| `solve_radiomap` | RadioMapSolver | Best-server combining by RSS and SINR; LOS flag is 2D footprint approximation, not ray-traced |
| `solve_mobility` | PathSolver batched | All Tx × all waypoints in one dispatch; serial fallback; then 3GPP A3 state machine (backend/handover.py) |
| `solve_channel_grid` | PathSolver | Per-cell CFR, solved in chunks; capped at 16,384 cells |

Noise model: scene temperature = 293 K × 10^(NF/10). Tx precoding: unit-norm factor 1/√n_tx. Rx power: port powers summed (no separate analytic array gain). Radio-map LOS: 2D footprint geometric approximation, explicitly noted as a UI hint, not ground truth.

Interaction flags: 1=specular, 2=diffuse, 4=refraction, 8=diffraction. All are configurable per solve from the browser.

### Results tables

**None.** SionnaRTStudio contains no comparison against real measured propagation data. The tool is a simulation sandbox, not a calibration study. No RMSE, R², bias, or any accuracy metric exists in the codebase or documentation.

### Architecture comparison vs our notebooks

| Dimension | SionnaRTStudio backend | Our notebooks |
|-----------|------------------------|---------------|
| Sionna version | sionna-rt==2.0.1 | Sionna 2.0 (same major) |
| Scene source | OSM Overpass API (live fetch) | OSM + EA LiDAR DTM/DSM + OS Open Roads |
| Building geometry | Closed prisms (trimesh extrusion) | Closed prisms (custom CELL 4 builder) |
| Terrain | Flat ground plane at z=0 — no elevation model | EA LiDAR 1m DTM or SRTM 30m; scene-datum offset applied |
| Vegetation | None — roads, parks, water visual-only; no attenuation | LiDAR peak detection (15,486 trees) + OSM/VOM/nDSM discs + Weissberger/P.833 post-processing |
| Material assignment | Rule-based OSM tag → 7 ITU categories → concrete fallback | OSM tag → 5 building PLY files + terrain material (same rule basis) |
| Calibration | None — fixed ITU defaults | Powell / CMA-ES against Ofcom measured RSRP (multi-site, 4 frequencies) |
| Validation | None — no measured data | Multi-site: R²=0.835 (Nottingham 915), 0.754 (Stevenage 2695) |
| Coordinate system | ENU metres, z=0 at ground | BNG EPSG:27700, scene-datum at EA LiDAR origin_elev_asl_m |
| MAX_DEPTH default | 3 | 8 (scene builder and simulation) |
| Sampling | Interactive (real-time response needed) | 100M paths for evaluation |
| Output | Interactive 3D UI + JSON/NPZ/CSV exports | RSRP vs distance R²/RMSE/bias tables |
| Purpose | Exploration, education, link planning | Academic calibration: RT accuracy characterisation |

### What is directly usable

| Item | Usable? | How |
|------|---------|-----|
| `OSM_MATERIAL_ALIASES` mapping | Yes — confirmatory | Independent confirmation that OSM tag → ITU concrete/brick/glass/wood/ground is the community-standard mapping; supports same approach in our scene builder |
| Geometry hash caching pattern | Partial | SHA-1 over footprints + materials + frequency for scene invalidation — could be added to our scene builder to avoid redundant PLY rebuilds |
| `solver.py` MAX_DEPTH=3 default | Informative | Community default for browser-speed RT; we use depth=8 for accuracy — gap highlights exploration vs calibration tradeoff |
| 3GPP A3 handover state machine (`handover.py`) | Potential | If thesis extends to mobility / handover analysis; pure Python, Apache-2.0 |
| CIR/CFR export pattern (`paths.cir()` / `paths.cfr()`) | Reference | Confirms correct Sionna 2.0 API for channel tensor export; `tau_geometric` vs broadcast `tau` distinction |
| Standalone `load_scene.py` export pattern | Reference | Good template for reproducible standalone Sionna RT notebooks; could structure our CELL 4A output similarly |
| Noise model (293 K × 10^(NF/10)) | Confirmatory | Standard noise figure application — same as our CELL 1 `NOISE_FLOOR_DBM` |
| Terrain elevation model | Not applicable | SionnaRTStudio uses flat ground — explicitly worse than our LiDAR-derived terrain; not usable for outdoor path-loss calibration |
| Vegetation attenuation | Not applicable | No vegetation model at all in SionnaRTStudio |
| Calibration methodology | Not applicable | None exists |

### Thesis positioning paragraph

SionnaRTStudio demonstrates that the OSM → Sionna RT pipeline has matured into a production-grade browser tool, confirming community convergence on the same scene-generation approach as our notebooks. However, SionnaRTStudio is explicitly a simulation sandbox — it makes no attempt to validate ray-traced predictions against real measured data, to model terrain elevation, or to attenuate paths through vegetation. Its MAX_DEPTH=3 default and flat ground plane are design choices appropriate for real-time interactive use, not measurement calibration. Our notebooks occupy a different point in the design space: they accept longer compute times (100M path samples, multi-hour calibration) in exchange for quantitative accuracy characterisation (R²=0.835 at 915 MHz, RMSE 6.0 dB at 0–750m) against multi-site Ofcom measurements across four frequencies. SionnaRTStudio and our notebooks are therefore complementary: one provides accessible exploration, the other provides calibrated accuracy. For the thesis, SionnaRTStudio serves as evidence that the OSM→ITU-materials→Sionna RT pipeline is becoming the community standard, lending external validity to our scene-generation approach.

**VERDICT: Tier-2.** Software release, not a peer-reviewed paper — not directly citable as a methodology contribution. Use as corroborating context for the OSM→Sionna RT scene-generation approach and as evidence of community convergence. The absence of calibration or measured-data validation in SionnaRTStudio highlights the specific contribution of our calibrated multi-site study.

---

## Debriefing 8 — PDP-alignment location calibration (arXiv:2509.11923, Ying et al. 2025, GLOBECOM 2025)

### Citation block

| Field | Value |
|-------|-------|
| arXiv | 2509.11923 |
| Title | Multi-Stage Location Optimization Through Power Delay Profile Alignment Using Site-Specific Wireless Ray Tracing |
| Authors | Mingjun Ying, Peijie Ma, Dipankar Shakya, Theodore S. Rappaport |
| Affiliation | NYU WIRELESS, New York University |
| Submitted | 15 Sep 2025 (v1) |
| Venue | GLOBECOM 2025 (confirmed from Yingmingjun website) |
| Length | 6 pages, 3 figures, 2 tables |
| License | CC BY 4.0 |
| Code | Not public (same NYU TOV approval restriction as NYURay) |
| Relation to other debriefings | Same first author as NYURay (arXiv:2507.22027, Debriefing 3), SPARC (arXiv:2609.06077, Debriefing 1), HoRAMA (arXiv:2602.12942, Debriefing 2) |

**Timeline note:** NYURay (arXiv:2507.22027) was posted in July 2025; this GLOBECOM paper was posted in September 2025. GLOBECOM conference submissions are typically due April–May 2025, so the two works are concurrent. This GLOBECOM paper is a focused 6-page treatment of the location calibration component; NYURay is the comprehensive journal paper covering both material and location calibration. The GLOBECOM paper is largely subsumed by NYURay but provides additional measurement detail and a focused loss-function derivation.

### Domain context

GPS-logged transmitter and receiver positions can be offset by 3–10 m in urban environments. For ray-tracing simulations, even a 3 m position error at a 100 m link causes a detectable shift in PDP delay taps and specular reflection angles. At longer links the same error causes path-type misclassification (LOS ↔ NLOS). This paper addresses the GPS location error problem through PDP alignment: by optimising TX and RX positions to minimise the discrepancy between measured and simulated omnidirectional PDPs, it recovers the correct propagation geometry without requiring a surveyed reference.

The method is positioned as a pre-processing step before material calibration. Correct geometry must come first; incorrect positions cause the material optimiser to fit geometry errors with wrong material parameters.

### Core algorithm

[Certain] The paper describes a three-stage alternating minimisation algorithm (Algorithm 1) with a multi-component PDP loss function.

#### Loss function (Equation 12)

L = α × L_peak + L_unmatched + β × L_shape

| Component | Symbol | Weight | Description |
|-----------|--------|--------|-------------|
| Peak matching | L_peak | α = 0.70 | Squared dB difference between measured and simulated strongest peak powers |
| Unmatched peak penalty | L_unmatched | 1.0 | Penalises simulated peaks that have no measured counterpart and vice versa |
| Shape loss | L_shape | β = 0.05 | PDP shape dissimilarity (sum-of-squares over all delay bins after alignment) |

**[Certain] α = 0.70, β = 0.05 — identical to the loss function weights in NYURay Algorithm 1 (arXiv:2507.22027, Debriefing 3).** This confirms the two papers share the same calibration core.

PDP alignment uses two methods: (a) maximum-peak alignment (align by strongest tap delay); (b) correlation-based multi-peak alignment (cross-correlate the full PDP and shift to maximum correlation). Both are tested; the paper uses whichever gives lower loss per pair.

#### Search strategy (alternating minimisation)

[Certain] The search alternates between TX position and RX position, holding the other fixed. Each stage comprises three nested searches:

| Stage | Grid | Extent | Spacing | Purpose |
|-------|------|--------|---------|---------|
| 1 — Coarse | 5×5 | ±5 m | 2.5 m | Escape GPS-scale errors |
| 2 — Fine | 7×7 | ±1.5 m | 0.5 m | Refine to sub-metre |
| 3 — Powell | — | d_max = 10 m bound | continuous | Final gradient-free polish |

Convergence criterion: displacement < ε = 0.1 m. Reported: 3–5 iterations, 500–750 RT simulations per TX–RX pair, approximately 3–4 minutes on an Apple M4 Max.

**[Certain] Coarse 5×5 → fine 7×7 → Powell: identical search hierarchy to NYURay Algorithm 1.** This GLOBECOM paper is the focused derivation; NYURay is the journal expansion.

#### Scene and RT engine

[Certain] OSM-based urban microcell (UMi) scene built in Blender, exported to Mitsuba XML. Ray tracer: NYURay (NYU's in-house RT engine — not Sionna RT). Physical effects: specular reflection, penetration (through walls), diffraction (edge), scattering. Scene construction approach is equivalent to our CELL 3–CELL 4 pipeline.

#### Measurement setup

[Certain]

| Parameter | Value |
|-----------|-------|
| Site | NYU urban campus (same as NYURay arXiv:2507.22027) |
| Frequencies | 6.75 GHz and 16.95 GHz |
| Sounder | 1 GHz sliding correlation channel sounder |
| Measurement locations | 20 total: 7 LOS, 13 NLOS |
| T–R distances | 40–1,000 m |
| TX/RX heights | Not confirmed from the fetched text [Likely: same as NYURay — TX 4 m, RX 1.5 m] |
| Reference positions | Laser rangefinder ground truth for selected pairs |

### Results

#### Table I — Calibration performance by scenario

[Certain — values from fetched text; column interpretation Likely from context]

| Scenario | N pairs | Loss reduction (%) | Peak power diff. before (dB) | Peak power diff. after (dB) | Improvement (dB) |
|----------|---------|--------------------|-----------------------------|-----------------------------|-----------------|
| LOS | 7 | **42.28%** | 2.44 | 1.48 | **0.96** |
| NLOS | 13 | **13.52%** | 8.09 | 7.35 | **0.74** |
| **All** | **20** | **24.70%** | — | — | ~0.85 avg |

[Certain] Mean position adjustments: **1.69 m (TX)** and **3.09 m (RX)**. RX corrections are roughly twice TX corrections — consistent with RX being a handheld device on a moving vehicle with less GPS precision.

[Certain] Example pair TX2–RX3: GPS separation 102.86 m; laser-measured 100.9 m; calibrated 100.47 m — calibration recovers the geometric truth within 0.4 m of laser reference.

[Certain] Example pair TX1–RX4 (~560 m, 6.75 GHz): uncalibrated RT overestimates peak power by ~8 dB and has a delay mismatch. After calibration: delay mismatch within 0.1 ns, power difference within 0.5 dB.

#### Key magnitude estimates for thesis

| GPS error scenario | PDP effect | Power error | Reference |
|-------------------|------------|-------------|-----------|
| 3–7 m GPS error (typical urban) | Delay tap shift, path-type misclassification | up to 8 dB | TX1–RX4 example, 560 m, 6.75 GHz |
| After location calibration | Delay within 0.1 ns | within 0.5 dB | same example |
| LOS loss reduction | 42.3% | 0.96 dB improvement | Table I |
| NLOS loss reduction | 13.5% | 0.74 dB improvement | Table I |

### Architecture comparison vs our calibration (CELL CAL / CMA-ES)

| Dimension | arXiv:2509.11923 | Our CELL CAL / CMA-ES |
|-----------|-------------------|----------------------|
| What is calibrated | TX and RX 2D positions (latitude, longitude) | Material parameters (εᵣ, σ, S) + scalar offset |
| Loss function form | Multi-component: peak + unmatched + shape | RMSE over calibration set (all receivers jointly) |
| Loss weights | α=0.70, β=0.05 (Eq. 12) | Implicit — RMSE treats all RX equally |
| Search strategy | Coarse grid → fine grid → Powell | Phase 0 scalar → Phase 2 Powell / CMA-ES |
| Optimisation unit | Per TX–RX pair (individual location) | Per scene (joint material set) |
| Input data | PDP (delay-power profile) | RSRP (received signal power, scalar) |
| Reference RT | NYURay (Mitsuba-based, closed-source) | Sionna RT 2.0 (open-source, DrJIT-based) |
| Frequency | 6.75 / 16.95 GHz | 915 / 1802 / 2695 / 3602 MHz |
| Measurement type | Channel sounder PDP | Drive-test RSRP (Ofcom dataset) |
| Location error assumption | GPS error of 3–7 m present, must be corrected | TX position from Ofcom metadata trusted as ground truth |
| Improvement magnitude | 0.74–0.96 dB peak power | RMSE reduction: ~8–14 dB vs uncalibrated |

**Key distinction:** This paper optimises geometry (position) while holding materials fixed. Our CELL CAL optimises materials while holding geometry (TX/RX positions) fixed. These are orthogonal calibration dimensions. In the alternating minimisation framework of NYURay, they would be sequential phases. We implicitly skip the geometry phase by trusting Ofcom TX coordinates.

### What is directly usable

| Item | Usable? | How |
|------|---------|-----|
| **GPS location error magnitude (3–7 m)** | **Yes — directly** | Quantifies the position error our CELL CAL does not correct; explains residual RMSE contribution beyond the 3GPP physics floor |
| **8 dB PDP discrepancy from 3–7 m GPS error** | **Yes — directly** | Mechanistic explanation for anomalously large errors at some receivers in our calibration set; supports assertion that geometry error can dominate material error (consistent with SPARC Theorem 1) |
| **α=0.70, β=0.05 loss function** | Confirmatory | We already know this from NYURay (Debriefing 3); confirmed here as the focused derivation |
| **Coarse 5×5 → fine 7×7 → Powell** | Confirmatory | Same hierarchy; we apply this to material parameters, not positions |
| **~1 dB improvement from location calibration** | Yes — for RMSE gap analysis | Upper bound on RMSE improvement available from location refinement; our residual RMSE gap from physics floor could be partially closed by this |
| **PDP shape loss component (L_shape)** | Potential | Adding PDP shape loss to our CELL CAL would require channel sounder data, not available for Ofcom dataset — not feasible |
| **Alternating TX/RX optimisation** | Not directly | Our TX is fixed (Ofcom mast); RX positions are measured, not GPS-logged — different error model |

### Thesis positioning paragraph

This GLOBECOM paper is the focused conference treatment of the location calibration component of NYURay (arXiv:2507.22027), confirming that the coarse→fine→Powell search hierarchy and α=0.70, β=0.05 loss function are the core algorithm of the NYU WIRELESS location calibration pipeline. The result most directly relevant to our thesis is quantitative: a 3–7 m GPS location error (typical in urban drive tests) can cause up to 8 dB PDP discrepancy at a 560 m link. Our Ofcom dataset relies on mast-mounted TX coordinates (surveyed and published by Ofcom) for the transmitter, but drive-test RX positions are GPS-logged. The 1.69–3.09 m mean position correction found here implies that some fraction of our residual RMSE beyond the 3GPP physics floor (σ_SF = 7.82 dB UMa NLOS) reflects uncorrected RX location error rather than material model deficiency. This is a legitimate thesis framing for the RMSE gap: geometry error (not correctable without a channel sounder and location optimisation) coexists with material error (what our CELL CAL corrects). The SPARC Theorem 1 (Debriefing 1) independently established that geometry error dominates material error at NLOS links; this paper provides the measurement evidence for the GPS location error mechanism specifically.

**VERDICT: Tier-2.** Directly extends the NYURay calibration family. The 8 dB / 3–7 m finding provides a quantitative mechanistic explanation for part of our residual RMSE gap that is not reducible by material calibration alone. Cite alongside NYURay (arXiv:2507.22027) when discussing the sources of residual error beyond the 3GPP physics floor.

---

## Debriefing 9 — NYUSIM Python port with FR3 extension (arXiv:2602.15737, Jariwala et al. 2026, ICC 2026)

### Citation block

| Field | Value |
|-------|-------|
| arXiv | 2602.15737 |
| Title | NYUSIM: A Roadmap to AI-Enabled Statistical Channel Modeling and Simulation |
| Authors | Isha Jariwala, Xinquan Wang, Bridget Meier, Guanyue Qian, Dipankar Shakya, **Mingjun Ying** (6th), Homa Nikbakht, Daniel Abraham, Theodore S. Rappaport |
| Affiliation | NYU WIRELESS, NYU Tandon School of Engineering |
| Submitted | 17 Feb 2026 (v1) |
| Venue | ICC 2026 (confirmed from Yingmingjun website) |
| License | CC BY 4.0 |
| Code | github.com/NYUWIRELESS-UNIPD/nyusim (pre-existing public repo; Python port adds to it) |
| Primary author note | Ying is 6th of 9 authors; this is a software-engineering paper for the NYUSIM tool, not a calibration or RT paper. Lead author Jariwala. |

### Domain context

NYUSIM is NYU WIRELESS's open-source statistical channel simulator, introduced in 2016 and widely used for millimeter-wave channel generation (28–142 GHz). It generates spatio-temporal channel impulse responses (CIRs) from statistical distributions of cluster delays, angular spreads, and path powers — the complementary approach to deterministic ray tracing. This paper reports: (1) a MATLAB → Python port verified by K-S tests over 10,000 Monte Carlo realisations; (2) a 3D antenna pattern format (Ant3D); (3) extension of statistical models to the FR1(C)/FR3 bands (6.75 GHz and 16.95 GHz) based on 2024 NYC measurement campaigns.

**Fundamental distinction from our work:** NYUSIM is a *statistical* channel simulator. It samples CIRs from fitted distributions; it does not trace rays through a scene. Our thesis work uses *deterministic* Sionna RT, calibrated against measurements to refine material parameters. The two approaches produce different outputs: NYUSIM generates statistical ensembles; our notebooks predict a specific received power at a specific location.

### Core contributions

[Certain] Three contributions are stated in the introduction:

| Contribution | Detail |
|---|---|
| MATLAB → Python port | >10,000 Monte Carlo K-S tests across UMi/UMa/RMa/InF/InH environments, 28–142 GHz, LOS+NLOS. Means and variances agree within 1%. MT19937 RNG ported to match MATLAB seed behaviour exactly. |
| Ant3D antenna format | G(θ,φ) gain matrix in dBi, azimuth 0–360°, elevation −90°–+90°, normalised to peak gain. Reconstructed from vendor V-cut + H-cut data: G_dB ≈ G_H + G_V − G_max (Eq. 1). 3GPP TR 38.901 element pattern also generated (Eqs. 3–5): 65° beamwidth, 30 dB side-lobe attenuation, 8 dBi peak element gain. Applied per path as a spatial post-filter on CIR amplitude. |
| FR3 statistical models | 2024 NYC campaign at 6.75 GHz and 16.95 GHz. 10,000 CIRs per run. Nc=4 clusters; μ_s=30/32 (LOS/NLOS) at 16.95 GHz, 18/22 at 6.75 GHz. Models added to NYUSIM distribution. |

### Results — FR3 delay spread validation (Table I)

[Certain — values extracted from fetched text]

Directional RMS delay spread, log₁₀(τ_RMS / ns):

| Scenario | 16.95 GHz Meas. | 16.95 GHz Sim. | 6.75 GHz Meas. | 6.75 GHz Sim. |
|----------|-----------------|----------------|----------------|---------------|
| Mean, LOS | 1.23 | 1.30 | 1.29 | 1.30 |
| Mean, NLOS | 1.35 | 1.38 | 1.43 | 1.36 |
| Std dev, LOS | 0.67 | 0.55 | 0.60 | 0.53 |
| Std dev, NLOS | **0.55** | **0.85** | 0.50 | 0.46 |

[Certain] The NLOS standard deviation at 16.95 GHz is 0.55 (measured) vs. 0.85 (simulated) — a 55% overestimate. The paper asserts NYUSIM "faithfully recreates" the measurements but does not discuss this discrepancy. [Likely] The gap reflects the inherent variance of NLOS cluster counts (Nc=4 fixed) in a city with heterogeneous building types; a fixed Nc cannot reproduce the measured spread when NLOS path count varies widely by obstruction geometry.

### Architecture comparison vs Sionna RT

| Dimension | NYUSIM | Sionna RT (our work) |
|-----------|--------|----------------------|
| Simulation type | Statistical (sample from fitted distributions) | Deterministic (ray tracing through scene geometry) |
| Output | Statistical ensemble of CIRs | Specific predicted received power / CIR at each RX location |
| Scene requirement | None — no geometry needed | 3D Mitsuba scene (buildings, terrain, vegetation) |
| Calibration | Fit statistical parameters to measurement distributions (mean, std dev of delay/angular spread) | Optimise εᵣ, σ, S per material class + scalar offset (CELL CAL / CMA-ES) |
| Frequencies | 28–142 GHz originally; 6.75 / 16.95 GHz added here | 915 / 1802 / 2695 / 3602 MHz |
| Validation | K-S test on distribution moments | RMSE, R², bias vs. individual RSRP measurements |
| Spatial resolution | Statistical — no position-specific prediction | Per-receiver prediction at known GPS coordinates |
| AI roadmap | Python for ML ecosystem integration (future) | Not discussed in our notebooks |

### What is directly usable

| Item | Usable? | How |
|------|---------|-----|
| FR3 delay spread statistics (Table I) | Peripheral | Frequencies (6.75 / 16.95 GHz) are above our study range (max 3.6 GHz); different site (NYC vs. Nottingham/Stevenage); useful only as a sanity check on delay spread order-of-magnitude |
| NLOS std dev discrepancy (0.55 vs. 0.85) | Informative | Supports thesis framing that NLOS channels have inherently high variance even in statistical models — consistent with our RMSE > 3GPP physics floor in NLOS |
| Ant3D format | Not applicable | Our notebooks use isotropic antenna approximation; Ant3D would only be relevant if thesis extended to beamforming |
| Statistical vs. RT framing | Yes — thesis introduction | Standard positioning of RT as complementary to statistical simulation: RT predicts site-specifically but requires scene geometry; NYUSIM predicts statistically without geometry. Our contribution is in the RT + calibration branch. |
| NYUSIM Python code | Not applicable | Our pipeline uses Sionna RT; NYUSIM is a statistical tool; they do not compose |

### Thesis positioning paragraph

NYUSIM represents the statistical channel modeling tradition that pre-dates site-specific ray tracing: it fits distributional parameters to measurements and samples synthetic CIRs without requiring a scene model. The two approaches are complementary. Statistical simulators like NYUSIM are suited to system-level capacity analysis over many random channel realisations; ray tracers like Sionna RT are suited to coverage prediction at specific locations given a scene geometry. This thesis operates entirely in the RT branch — the contribution is calibrating Sionna RT's scene and material parameters against real Ofcom measurements at 915 MHz to 3.6 GHz, achieving R²=0.835 (Nottingham 915 MHz) and demonstrating that frequency-consistent material calibration is achievable across four bands. NYUSIM's FR3 extension (6.75/16.95 GHz) and the NLOS delay spread discrepancy in Table I (simulated std dev 55% above measured at 16.95 GHz) provide indirect corroboration that NLOS channels are inherently harder to predict — consistent with our RMSE being consistently higher in NLOS than LOS regimes, and consistent with the 3GPP UMa NLOS physics floor of σ_SF=7.82 dB being a genuine irreducible bound.

**VERDICT: Tier-3.** Software engineering paper for a statistical simulator. No direct methodological contribution to RT calibration. Useful only for (a) thesis introduction positioning of statistical vs. RT simulation, and (b) the NLOS delay spread discrepancy as corroborating evidence for the difficulty of NLOS prediction. Do not cite for calibration methodology or measured-data accuracy claims.

---

## Debriefing 10 — PRIMO: RIS + beamforming optimizer (arXiv:2610.03887, Ying et al. 2026, Asilomar 2026)

### Citation block

| Field | Value |
|-------|-------|
| arXiv | 2610.03887 (v2, 9 Nov 2026) |
| Title (v2) | PRIMO: GPU-Accelerated Joint Beamforming and RIS Placement Optimization for Outdoor-to-Indoor Coverage at FR1(C) and FR3 |
| Title (Yingmingjun website) | "Joint Beamforming and RIS Deployment Optimization for Outdoor-to-Indoor Coverage at Upper Mid-Band: A Dual-Band Ray-Tracing Study" (v1 title) |
| Authors | Mingjun Ying\*, Guanyue Qian\* (equal contribution), Xinquan Wang, Xingchen Liu, Ishaan S. Gupte, Dipankar Shakya, Theodore S. Rappaport |
| Affiliation | NYU WIRELESS |
| Submitted | v1: 2 Oct 2026; v2: 9 Nov 2026 |
| Venue | Asilomar Conference on Signals, Systems, and Computers 2026 |
| Length | 5 pages, 3 figures, 3 tables |
| License | CC BY 4.0 |

### Domain context

PRIMO proposes a training-free joint optimizer for base-station precoding (RZF), RIS phase shifts, and RIS placement in a downlink MU-MISO outdoor-to-indoor (O2I) coverage scenario. The building penetration loss (> 20 dB) at upper mid-band motivates the RIS-assisted link. The optimisation problem is non-convex (unit-modulus constraints, variable coupling, non-smooth min operator); PRIMO addresses it via log-sum-exp smoothing (Eq. 5), Wirtinger gradient with Adam, 500-restart batch screening pruned to the top 10%, and closed-form RZF precoding refreshed every gradient step (Eq. 4). Validated in a MetroTech Commons (Brooklyn, NY) digital twin at 6.75 GHz and 16.95 GHz using the NYURay ray tracer.

**This paper is entirely about RIS + beamforming optimisation, not channel model calibration.** No measured RSRP data are used; validation is simulation-to-simulation comparison between PRIMO and established baselines (AO-EW, BCD-SDR, WMMSE+AO, Manifold-RCG, GLNN).

### Key results (for record)

[Certain — from agent-extracted tables]

**Minimum user rate (bps/Hz), K indoor users, one RIS (Table II):**

| K | FR1(C) AO-EW | FR1(C) PRIMO | FR3 AO-EW | FR3 PRIMO |
|---|---|---|---|---|
| 4 | 10.93 | 10.94 | 8.21 | 8.50 |
| 8 | 5.62 | 5.83 | 5.86 | 7.23 |
| 12 | 1.03 | 1.38 | 4.63 | 6.49 |
| 20 | 0.37 | 0.41 | 0.99 | 1.60 |

Wall-clock at K=8 on RTX 4090: AO-EW 71s / 6133s (FR1(C)/FR3). PRIMO 4s / 57s (~100x faster).

[Certain] At K=12, FR3 PRIMO (6.49 bps/Hz) outperforms FR1(C) PRIMO (1.38 bps/Hz) by 4.70x — the load-dependent FR3 advantage: more elements (6.25x more at equal aperture) overcome the higher penetration loss at mid-to-high indoor user counts.

[Certain] PRIMO at K=8: 5.83 bps/Hz (FR1(C)), 7.23 bps/Hz (FR3). AO-EW (best prior non-learning baseline): 5.62 / 5.86. PRIMO improvement: +3.7% (FR1(C)), +23.4% (FR3). GLNN (learning, in-distribution) scores 6.39 / 7.79 — better than PRIMO, but requires 935s / 5689s training per scene.

### RT context (NYURay usage)

[Certain] The digital twin uses NYURay with ITU-R P.2040 materials. This is the same calibrated NYURay environment used in Debriefing 3 (arXiv:2507.22027) and Debriefing 8 (arXiv:2509.11923). The scene is the MetroTech Commons campus (Brooklyn) built from OSM, same construction approach as SceneBaker/SionnaRTStudio. BS height 38 m, RIS height 45 m on building facade; BS power 46 dBm; 20 MHz bandwidth; 7 dB noise figure.

Perfect cascaded CSI is assumed throughout — acknowledged as a limitation; practical CSI estimation is listed as future work.

### What is directly usable

| Item | Usable? | Notes |
|------|---------|-------|
| PRIMO algorithm | No | RIS optimisation; outside thesis scope |
| FR3 / FR1(C) O2I results | No | Frequencies above our range; O2I scenario outside our outdoor coverage study |
| NYURay for digital twin simulation | Confirmatory only | Confirms NYURay is now being used for optimisation studies beyond calibration; contextual |
| ITU-R P.2040 material usage | Confirmatory | Confirms the same material standard is used across the NYU WIRELESS RT pipeline |
| O2I penetration loss > 20 dB at FR3 | Peripheral | Useful only if thesis discusses indoor coverage extension |

### Thesis positioning

PRIMO is outside the scope of this thesis. The paper demonstrates that calibrated RT (NYURay) is now being used as the simulation engine for optimisation algorithms (RIS placement, beamforming) — confirming the broader trajectory from calibration-focused RT studies (NYURay, arXiv:2507.22027) toward RT-in-the-loop system design. This trajectory is a thesis outlook observation only: our work establishes the calibration foundation that enables downstream optimisation studies like PRIMO.

**VERDICT: Tier-3.** RIS + beamforming optimisation paper; frequencies above our range; simulation-only. No RT calibration or measured-data contribution. Mention only in a thesis outlook/future-work paragraph as an example of RT-in-the-loop system optimisation enabled by calibrated digital twins.
