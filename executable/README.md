# MirTS and MirTS-GPU: executable programs

The Docker image `mirts-sukp:1.0.0` has two programs for the set-union knapsack problem (SUKP). MirTS (mirror tabu search) runs on the
processor, and MirTS-GPU makes the same search on an NVIDIA graphics card (GPU). They read any instance in the format of the published
benchmark. The image has the compiled programs, without their source code. The data of the study of both programs are at
<https://github.com/rubincus/sukp-mirts-results>.

## Requirements

- Docker on Linux (x86-64), or Docker Desktop with WSL 2 on Windows.
- For MirTS, a processor with AVX2 and FMA: Intel Core from the fourth generation on, or AMD Ryzen.
- For MirTS-GPU, an NVIDIA GPU of the Volta generation (compute capability 7.0) or later, with driver 525 or later on Linux and 528 or
  later on Windows. Linux also needs the NVIDIA Container Toolkit.

The commands below are for Bash on Linux and for PowerShell on Windows.

## Load the image

The file `mirts-sukp-1.0.0.tar.gz` is attached to the release
[mirts-1.0.0](https://github.com/rubincus/sukp-mirts-results/releases/tag/mirts-1.0.0). Its SHA-256 is in `SHA256SUMS`.

```sh
docker load -i mirts-sukp-1.0.0.tar.gz
docker run --rm --gpus all mirts-sukp:1.0.0 info
```

`info` shows the processor and the GPU that the programs find. On a computer without an NVIDIA GPU, leave out `--gpus all`.

## Run

The image includes an instance of Set L, to try the programs:

```sh
docker run --rm mirts-sukp:1.0.0 cpu /examples/sukp_5000_7500_0.005_0.75.txt.gz --seconds 10
docker run --rm --gpus all mirts-sukp:1.0.0 gpu /examples/sukp_5000_7500_0.005_0.75.txt.gz --seconds 10
```

To run other instances, mount their folder on `/data`. The next commands start from a folder with the file `instance.txt`, which can also be
compressed with gzip:

```sh
docker run --rm -v "${PWD}:/data" mirts-sukp:1.0.0 cpu instance.txt --seconds 60 --seed 1 --output result.json
docker run --rm -v "${PWD}:/data" --gpus all mirts-sukp:1.0.0 gpu instance.txt --seconds 60 --seed 1 --output result.json
docker run --rm -v "${PWD}:/data" mirts-sukp:1.0.0 verify instance.txt result.json
```

On Linux, add `--user $(id -u):$(id -g)` after `--rm`, so that the result files belong to you.

| Option | Meaning |
|---|---|
| `--seconds S` | time limit of the search (default 60) |
| `--moves K` | limit of moves of each trajectory, in place of the time limit |
| `--target P` | stops when the profit reaches P |
| `--seed N` | seed (default 1) |
| `--trajectories B` | number of trajectories. MirTS uses 64 by default, and MirTS-GPU, those that fit on the GPU at once |
| `--threads H` | processor threads of MirTS (default 1) |
| `--level L` | level of the entry score, 0 or 1. By default, the rule of the study chooses it |
| `--device D` | number of the GPU (default 0) |
| `--output FILE` | writes the result in JSON |
| `--quiet` | does not show the progress |

## Repeat the runs of the study

The default options are the final configuration of the study. The files `data/runs_*.csv` of the repository give the seed, the time limit and
the number of trajectories of each run. This command repeats the first run of `data/runs_card_new.csv`, from the folder of the repository:

```sh
docker run --rm -v "${PWD}/instances/L:/data" --gpus all mirts-sukp:1.0.0 gpu sukp_5000_10000_0.005_0.75.txt.gz --seconds 60 --seed 301 --trajectories 336
```

The search depends only on the seed and the number of trajectories. The time limit decides how many moves it makes, so a faster computer goes
further in the same search. With `--moves` in place of `--seconds`, the result is the same on any computer and with any number of threads. The
example reaches the profit of the table, 219,142, with `--moves 191771`, the value of the column `moves_per_trajectory_to_best`.

MirTS-GPU has kernels for the sizes of the 180 instances of the study, and it also runs any other size up to 10,000 items and 10,000 elements.
When the number of elements is not one of those of the study, its random numbers are different from those of MirTS with the same seed.

## Result file

`items` has the chosen items, numbered from 0 in the order of the instance file, and `profit` and `weight` are the values of that solution.
`trace` has one row per improvement: seconds, profit, weight, trajectory, and moves of that trajectory. Before writing the file, the
program recomputes the profit and the weight from the instance. `verify` repeats this check on a stored result.

## Tests

The file `TEST_REPORT.md` of the repository compares the image with the runs of the study.

## Terms of use

The programs are free of charge for research, teaching and evaluation (`LICENSE.txt`). Please cite the article when you use them.
