# GPU-RNTS for the Set-Union Knapsack Problem: results and reproducibility

This archive contains the solution witnesses, experimental observations, published comparison data, and figure/table scripts supporting the SUKP study by **Jose Garcia**, Pontificia Universidad Católica de Valparaíso, Chile. Contact: **jose.garcia@pucv.cl**.

The independent verifier and all analysis scripts run on the CPU. They do not require the private optimizer or CUDA. This repository contains no optimizer implementation, CUDA kernels, or temperature-controller source.

## What is included

| Study | Instances | Runs | Nominal search budget |
|---|---:|---:|---|
| Main benchmark | 132: Set I 60, Set II 54, Set III 18 | 1320: ten per instance | 200 s for 130 instances; 500 s for two Set III instances |
| Paired temperature comparison | 3 from Set III | 60: two policies × ten seeds × three instances | 800 s |
| Initial parameter screening | 6 selected cases | 108 | 200 s |
| Fixed-temperature confirmation | 6 selected cases | 120 | 200 s |

The archive provides **132 best solution witnesses**, **1608 run certificates**, and the complete exported observations for these four studies. The last two studies are exploratory evidence and are not additional repetitions of the main benchmark. The 60 temperature runs also remain separate.

At the assigned main-benchmark budgets, GPU-RNTS matches all **132 published BKV**, with **1291 attainments in 1320 runs**. At the common 200-second observation limit it matches 131 BKV, with 1286 attainments. Against the published ANRMA averages, its main-benchmark averages are higher/equal/lower on **16/112/4** instances. These are comparisons with the reported numerical values; matching a BKV is not a proof of optimality.

The baseline uses 128 trajectories, fixed temperature 0.03, stagnation threshold 300, and mixed restarts. A trajectory is an internal search process, not an independent experimental repetition. The two 500-second cases are `SUKP_Set_III:sukp_4850_5000_0.15_0.85` and `SUKP_Set_III:sukp_5000_4850_0.10_0.75`.

## Quick start

Clone the archive with ordinary Git; Git LFS is not required:

```bash
git clone https://github.com/rubincus/sukp-gpu-rnts-results.git
cd sukp-gpu-rnts-results
python tools/check_integrity.py
python verify_solutions.py
python verify_solutions.py --all --report verification/local_audit.json
```

Use Python **3.10 or later** for the verifier, which uses only the standard library. Its default checks the 132 best witnesses. `--all` checks those witnesses plus all 1608 run certificates, for **1740 checks**. The archive was independently checked with zero failures before publication; see `verification/independent_certificate_audit.json`.

To verify one witness:

```bash
python verify_solutions.py --solution solutions/best/SUKP_Set_I/sukp_1000_1000_0.10_0.75.json
```

Optionally pass `--instance path/to/original.txt` to use a separately downloaded original input. Compressed `.txt.gz` inputs are also supported. The input must match the declared SHA-256 digest. Dataset-qualified identities prevent similarly named instances from different sets from being confused.

For each certificate, the checker independently reconstructs the selected items' complete element union and checks exact integer profit, union weight, capacity, dimensions, input identity, and selection hash. An element covered by multiple selected items is charged once. Invalid inputs, duplicated or out-of-range indices, altered claims, and infeasible selections cause failure. The checker verifies final selections; it does not certify global optimality, discovery times, or overwritten intermediate selections.

## Reproduce the numerical checks, figures, and tables

Use Python **3.11 or later** with the pinned NumPy/Matplotlib versions for artifact generation.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python analysis/check_raw_evidence.py
python analysis/rebuild_artifacts.py
```

`check_raw_evidence.py` checks the compressed log hashes, links all 1608 raw observations to their certificates, and recomputes the main benchmark's Best, Avg and sample std from its 1320 original run observations. `rebuild_artifacts.py` generates all **three figures and seven numerical tables** used in manuscript revision 7 and its supplement. No GPU or private code is used.

| Output | Script / evidence |
|---|---|
| `figures/cuda_execution.*` | `analysis/draw_cuda_execution.py`: architecture schematic |
| `figures/reference_attainment.*` | `analysis/rebuild_artifacts.py`: main-benchmark reference arrivals |
| `figures/memory_diversity.*` | `analysis/build_review_analyses.py`: structural-distance diagnostics |
| `tables/full_I.tex`, `full_II.tex`, `full_III.tex`, `times.tex` | `analysis/build_group_tables.py`: per-instance literature comparisons and timing |
| `tables/temperature.tex` | `analysis/build_temperature_table.py`: completed 800 s comparison |
| `tables/budget_summary.tex`, `temperature_paired.tex` | `analysis/build_review_analyses.py`: common-budget and paired analyses |

The scripts overwrite generated artifacts. Numerical tables reproduce the archived manuscript values; PDF metadata or rendering can vary with software versions. The environment used for publication checks is recorded in `verification/package_validation.json`.

![Observed reference attainment](figures/reference_attainment.png)

## Files and provenance

| Path | Contents |
|---|---|
| `instances/manifest.json` | Exact original input digests, dimensions, capacities, BKV and attribution |
| `instances/SUKP_Set_*/` | All 132 original numerical inputs, individually gzip-compressed |
| `solutions/best/` | One best main-benchmark witness per instance |
| `solutions/summary.csv` | BKV, Best, Avg, sample std, run counts, budgets and witness paths |
| `solutions/all_runs/` | Final certificates for every archived run |
| `data/raw/` | 53 gzip JSONL chunks with complete traces, diagnostics and final selections |
| `data/raw/manifest.json` | Chunk hashes, original full-log hashes and record counts |
| `data/audited_132.json`, `run_results.csv`, `instance_results.csv` | Main benchmark and measurement definitions |
| `data/published_*_instances.csv` | Published values with algorithm and source provenance |
| `data/temperature_800/` | Protocol, completed observations and independent temperature audits |
| `data/exploratory/`, `exploratory_inventory/` | Prior parameter studies, with their separate scope |
| `data/review_evidence_v6.json`, `graybox_diagnostic.json` | Observations used by the structural and common-cutoff analyses |
| `data/evaluator_validation/` | Historical evaluator correctness reports; not a performance experiment |
| `analysis/`, `figures/`, `tables/` | CPU-only generation scripts and their outputs |
| `verification/` | Archive verification results |
| `provenance/`, `SHA256SUMS.json` | Export history and archive integrity |
| `references.bib` | Bibliographic metadata for the associated study |

The original instances come from [Zequn Wei's SUKP collection](https://github.com/Zequn-Wei/SUKP). The fixed BKV reference is the published ANRMA evaluation, [Wei et al. (2026)](https://doi.org/10.1016/j.swevo.2026.102289). Other published results retain their individual source/table/page provenance. Copyrighted research PDFs are not redistributed.

Raw observations retain all numerical measurements. Absolute machine-local research paths were normalized and JSON whitespace was compacted for publication. Original log and line hashes are preserved separately from exported-file hashes; they must not be interchanged. `selection_sha256` is SHA-256 of the length-`m` vector of bytes 0/1 in item order, not of its printed JSON representation. Certificates link back to the exact exported log chunk and record offset. Best witnesses are selected within the ten main runs by highest profit, then earliest observed time to that profit, then lowest seed; the archived additional studies do not improve these objective values.

## Measurement and reuse notes

GPU time to best is the first synchronized observation of each run's final incumbent, with all ten main runs contributing to the mean. The search clock includes synchronization, transfers and profiling, but excludes setup, compilation and warm-up. Budgets are checked at batch boundaries and can be slightly exceeded. Common-cutoff statistics use only observations no later than the cutoff.

Published methods retain their reported hardware, stopping rules and time definitions. Their time values therefore do not establish a controlled hardware speedup. Historical five-seed plans in diagnostic records are provenance; they are not the sample size of the completed benchmark. The planned same-policy evaluator performance control was not executed and is not represented as a completed experiment.

See [RIGHTS.md](RIGHTS.md) for attribution and current licensing status. No archive DOI has been assigned. Until a publication/DOI is available, identify this repository and the exact commit used in a citation.
