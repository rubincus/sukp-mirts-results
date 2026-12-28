# Set-union knapsack problem: new instances, values and solutions of a tabu search derived from the structure of the problem

In the set-union knapsack problem (SUKP), each item earns a profit and needs a set of elements, and each element has a weight that is paid
once. A solution is a set of items, and the total weight of the elements that they need cannot exceed the capacity.

This repository holds the data of the computational study of MirTS (mirror tabu search), a tabu search for the SUKP whose decisions are
derived from the structure of the problem. MirTS runs on one processor thread, and MirTS-GPU is the same search on a graphics card. The
repository has 48 new instances with 5,000 to 10,000 items, 12 instances with patterns (Set P), 12 instances used for tuning, and the
value and the solution of each of the 11,909 runs. Every solution can be checked with the script included here.

## Contents

| File | Content |
|---|---|
| `instances/L`, `instances/XL` | the new instances: 30 with 5,000 to 7,000 items (Set L) and 18 with 8,000 to 10,000 (Set XL) |
| `instances/P` | the twelve instances with patterns, with 7,000 items and 5,500 elements (Set P) |
| `instances/tuning-sparse`, `instances/tuning-dense` | the twelve instances used to tune the parameters |
| `data/instances.csv` | size, density, capacity, pattern and SHA-256 of the 204 instances |
| `data/best_known_values.csv` | best published and best known value of the 180 instances of the study, and the methods and the number of runs that reach it |
| `data/indicators.csv` | the quantities that say where each decision of the method should matter |
| `data/pattern_instances.csv` | the pattern of each instance of Set P, these quantities, and the best profit found |
| `data/groups_of_items_and_elements.json` | the group of each item and of each element, in the order of the file, in the three instances with groups |
| `data/gain_seen_by_each_level.csv` | fraction of the exact gain that levels 0 and 1 see, in the 66 instances of Sets III, L and XL |
| `data/tuning_instances.csv` | reference value of the six dense tuning instances, and best profit found in the twelve |
| `data/runs_*.csv` | one row per run |
| `data/lives_*.csv` | one row per complete life of a run: its number, its end in moves, and its best profit |
| `data/speed_*.csv` | seconds of the same search on the card and with 1 to 32 processor threads, by the number of trajectories on the card, and by the way of evaluating the moves |
| `data/check_card_and_processor.csv` | 30 test runs made on the card and on the processor, and the arrays in which they differ |
| `solutions/runs_*.jsonl.gz` | the same runs, with the items of the best solution and the improvements during the run (seconds, profit and, for MirTS and MirTS-GPU, moves of each trajectory) |
| `solutions/best_known_solutions.json` | the solution behind each best known value |
| `scripts/verify_solutions.py` | recomputes the profit and the weight of every solution |
| `executable/` | instructions, terms of use and tests of the executable version of MirTS and MirTS-GPU |

## Runs

An instance is identified by `set` and `instance` together. The groups of runs are:

- `runs_one_thread_published`: the 132 published instances with one processor thread: MirTS and ANRMA (1,320 runs). A run of MirTS ends when it reaches the best known value. A run of ANRMA uses its whole limit, which was first 20 s. When it did not reach the best known value, it was repeated with the same seed and with 100, 500 and 1,000 s, up to the limit of the instance. The last run of each seed is given.
- `runs_one_thread_new`: the 48 new instances with one processor thread (960 runs): MirTS, ANRMA and KBTS with 1,000 s, and ANRMA also with 200 s. These 240 runs of 200 s were a trial before the comparison. They make the same searches as those of 1,000 s with the same seed, which take about 9% longer to reach the same solutions. The study reads the values at 200 s in the runs of 1,000 s, for both methods.
- `runs_card_published`: the 132 published instances on the graphics card, 5 s in Sets I and II and 60 s in Set III (660 runs).
- `runs_card_new`: the 48 new instances on the graphics card, 60 s (240 runs).
- `runs_card_1000s`: one run of 1,000 s on the graphics card for each of the 48 new instances and of the 12 of Set III with 2,850 items or more (60 runs).
- `runs_ablation_twelve`: one decision changed at a time, on the card, in six instances of Set L and six of Set III, and the two levels of the entries in all the new instances (1,530 runs). In the other 42 new instances, the runs of the complete method are those with the level given by `entries_scored_at_level` in `data/indicators.csv`, because the rule of the method chooses it before the search.
- `runs_ablation_new_value`: the same variants in the instance whose best published value was improved (90 runs).
- `runs_ablation_new_instances`: four of the variants in the other 42 new instances (840 runs). They use the seeds of `runs_ablation_twelve`, which has the runs of the complete method.
- `runs_ablation_joint`: the joint variant in the 48 new instances (240 runs). They use the seeds of `runs_ablation_twelve`, which has the runs of the complete method.
- `runs_tabu_memory`: keeping or clearing the tabu memory between lives (60 runs).
- `runs_patterns`: the 12 instances of Set P on the graphics card, 10 s (420 runs): the two levels of the entries, four other variants and the joint variant. The runs of the complete method are those with the level given by `entries_scored_at_level` in `data/pattern_instances.csv`.
- `runs_patterns_one_thread`: the 12 instances of Set P with one processor thread, 1,000 s (125 runs): MirTS and ANRMA, and MirTS with the entries scored at level 1 in the instance where the measured rate gives a level different from that of the rule.
- `runs_joint_published`: the complete method and the joint variant with one processor thread and the same seeds, in the 132 published instances (1,320 runs). A run ends when it reaches the best published value.
- `runs_ablation_one_thread`: the variants with one processor thread, in the same twelve instances (1,080 runs).
- `runs_one_thread_trajectories`: MirTS with 16, 32, 64, 128 and 256 trajectories on the twelve tuning instances (264 runs). Five seeds, and two with 256.
- `runs_sensitivity`: one parameter moved at a time, on the twelve tuning instances (2,700 runs).

| Column | Meaning |
|---|---|
| `method` | MirTS (one processor thread), MirTS-GPU (graphics card), ANRMA (Wei et al., 2026, with the program of its authors) or KBTS (Wei and Hao, 2021, compiled from the source of its authors) |
| `hardware` | a fast core of an Intel Core i9-13900KF, or an NVIDIA GeForce RTX 5080 |
| `variant` | the change made in the method (see below), or the parameter that was moved |
| `trajectories` | number of trajectories of MirTS or MirTS-GPU |
| `time_limit_s` | time limit of the run, in seconds |
| `profit` | best profit within the limit |
| `solution_profit`, `weight` | profit and weight of the stored solution |
| `seconds_to_best` | seconds until the stored solution was found |
| `moves` | moves of all the trajectories. The programs of ANRMA and KBTS do not report this number |
| `moves_per_trajectory_to_best` | moves of each trajectory until the stored solution was found |
| `iterations_of_kbts` | iterations of the tabu search of KBTS |
| `pair` | result of the pair that this run forms with the run of the complete method (in `runs_sensitivity`, of the final values) with the same instance and the same seed: `won`, `tied` or `lost` by this run |

On the new instances, the processor ran at about 5.1 GHz in the runs of ANRMA and in about a third of those of MirTS. It ran at 4.4 GHz in the
other runs of MirTS, in those of KBTS, in `runs_one_thread_published` and in the ablation with one thread. In `runs_patterns_one_thread`, it
ran at about 5.3 GHz for both methods. The runs with several numbers of trajectories and those of `runs_joint_published` were made at its
normal speed. In `speed_card_and_processor`, one thread ran at 5.3 to 5.5 GHz, and the fast cores at 4.8 to 5.0 GHz with 32 threads.

In 44 runs, `solution_profit` is higher than `profit`: their last moves ended a few hundredths of a second after the limit. The study uses
`profit` to compare the runs, and the highest value of all the runs as the best known value.

In the study, two runs with the same instance and the same seed form a pair. On the new instances, the higher `profit` wins, and equal profits
tie. In Set III, the run that first reaches the best published value wins. Two runs of this set tie when they make the same search up to that
value and their times differ by less than 5% or 0.06 s. The card is read every few hundredths of a second, so the moves of the same search can
differ by up to two readings. The runs of the tuning instances follow the same rule in the dense ones, with the
reference value. In the sparse ones, the higher `profit` wins, and with equal profits the run that obtained it first.

## Terms

A solution is *closed* when it has every item whose elements are already covered. The *users* of a covered element are the chosen items that
need it. A chosen item has *own* elements when it is their only user.

| Column | Meaning |
|---|---|
| `opening_rate_before_the_search` | expected number of other items, missing a single element, that one entry makes free. It is computed from the size, the density and the capacity |
| `opening_rate_measured` | the same number measured at a closed solution: mean, over the items left out, of the number of items with one missing element that each one would make free by entering. It is averaged over three solutions built without search |
| `entries_scored_at_level` | 1 when the rate computed before the search is at least 0.05: the score of an item also counts the profit of the items that are missing a single element, which it needs. 0 when the score counts only its own profit |
| `release_rate` | expected number of other elements, with a single user, that are released when an element is uncovered, at the best known solution |
| `share_without_own_elements` | fraction of the chosen items without own elements |
| `users_per_covered_element` | mean number of users of a covered element |
| `items_in_the_interval` | number of items in the closed union of two solutions and outside their common part; mean over the pairs of different solutions among the five runs of MirTS-GPU, of 60 s, or of 10 s in Set P |
| `entry_level_0`, `entry_level_1`, `exit_level_0`, `exit_level_1` | gain seen by the score of each level, divided by the exact gain; mean over the candidates |

In `data/indicators.csv`, the quantities of a solution are those of the best known one. In `data/pattern_instances.csv`, they are means over the
solutions of the five runs of 10 s of the complete method.

A *trajectory* is one of the searches of the population. A *life* ends when the best solution of the population has not improved during a number
of common copies. All the trajectories then start again from the empty solution.

## Variants

Each variant changes one decision of the method. The *joint variant* changes five at once: a single item leaves, a free item enters only when it
is chosen as an entry, every entry is scored at level 0, restarts take out items, and the crossover is that of ANRMA. *K* is the common part of
the two parents of a crossover, and their interval has the closed solutions between *K* and their closed union.

- `the complete method`
- `entries are always scored at level 1`
- `joint variant`
- `free items do not enter together`
- `no exits by element`
- `only the best exit is examined`
- `entries are always scored at level 0`
- `no trajectory crosses`
- `a random part is kept instead of the common items`
- `crossover with items of the parents only`
- `crossover with all the items`
- `crossover of ANRMA`
- `crossover with an interval of any size`
- `crossover also between equal solutions`
- `restarts take out items`
- `no tabu phase`
- `tabu phase with unlimited patience`
- `all trajectories cross`
- `single life`
- `each life starts with an empty memory`

In `runs_sensitivity`, `variant` gives the parameter that was moved and its value. All the others keep the final values. When a parameter has
several values in brackets, the trajectories are divided among them in equal parts.

| Name | Parameter | Final value |
|---|---|---|
| `temperatures` | temperatures of the construction | [0.32, 0.02] |
| `entries` | entries examined per exit | [2, 1] |
| `exits` | exits examined | [2, 1] |
| `patience` | moves without improvement that end a tabu phase, divided by the size of the best solution | 4 |
| `memory_positions` | positions of the tabu memory of a trajectory | 65536 |
| `restart_uncovers` | 1: a restart uncovers elements; 0: it takes out items | 1 |
| `smallest_d` | smallest probability of a restart | 0.12 |
| `range_of_d` | largest probability of a restart minus the smallest one | 0.58 |
| `empty_restarts` | one restart in this many begins from the empty solution | 5 |
| `eighths_that_cross` | eighths of the trajectories that use crossovers | 4 |
| `smallest_interval` | smallest size of the interval for a crossover | 32 |
| `uncovered_in_crossover` | largest probability with which a crossover takes out an item of *K*, by uncovering elements | 0.05 |
| `moves_between_copies` | moves of each trajectory between two common copies | 512 |
| `copies_that_end_a_life` | common copies without improvement that end a life | 20 |
| `memory_cleared` | 1: each life begins with an empty tabu memory | 0 |

## Results in brief

- The best published value is reached in the 132 published instances, and one of them is improved: `sukp_5000_4850_0.15_0.85` of Set III, from 8,085 to 8,094.
- `data/best_known_values.csv` gives the reference values of the 48 new instances.

## Format of the instances

The files have the format of the published benchmark: the number of items `m`, the number of elements `n` and the capacity, the profits, the
weights, and a matrix with one row per item and one column per element, with a 1 when the item needs the element. The name `sukp_m_n_a_b` gives
the density `a` and the ratio `b` between the capacity and the total weight. The dense tuning instances have a fifth number, which tells apart
the instances with the same four values. The items of a solution are numbered from 0, in the order of the file.

The names of Set P end with the pattern, the feature that Sets L and XL do not have:

- `groups`: the items and the elements are divided at random into ten groups of equal size. On average, 80% of the elements that an item needs
  belong to its own group.
- `popular` (popular elements): the elements are ranked at random, and the probability that an item needs the element of rank *r* is
  proportional to 1/√*r*.
- `correlated` (proportional profits): the profit of an item is proportional to the weight of its elements, with a random factor between 0.9
  and 1.1.
- `tight` (low capacity): the capacity is 30% of the total weight.

The 132 published instances are not redistributed. They are available at <https://github.com/Zequn-Wei/SUKP>, and `data/instances.csv` gives
the SHA-256 of each file used here.

## Verify the solutions

```sh
python scripts/verify_solutions.py                      # the instances of this repository
python scripts/verify_solutions.py PATH/TO/INSTANCES    # also the published ones
```

## Executable version

The release [mirts-1.0.0](https://github.com/rubincus/sukp-mirts-results/releases/tag/mirts-1.0.0) has a Docker image with the compiled MirTS
and MirTS-GPU. The image runs both programs on other instances in the format above, and it repeats the runs of the complete method in this
repository from their seeds. `executable/README.md` gives the requirements and the commands, and `executable/TEST_REPORT.md` compares the
image with the runs.

## Source code

The source code of MirTS and MirTS-GPU is available from the author upon reasonable request.

## License

The data are distributed under the Creative Commons Attribution 4.0 International license. The executable version has its own terms of use, in
`executable/LICENSE.txt`: it is free of charge for research, teaching and evaluation.
