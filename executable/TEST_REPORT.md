# Tests of the image

These tests compare the image `mirts-sukp:1.0.0` with the runs of the study. They were made on 28 December 2026, on the computer of the study:
an Intel Core i9-13900KF processor and an NVIDIA GeForce RTX 5080 graphics card (driver 610.88), with Docker 29.2.1 on Windows 11. The
runs of the study used the same programs outside Docker.

| Test | Runs | Result |
|---|---|---|
| MirTS in the 132 published instances | the 660 runs of MirTS in `data/runs_one_thread_published.csv`, with their seeds and a limit of 20 s | The improvements are the same, one by one, in the 660 runs (28,196 improvements). 647 runs reach the best known value within the limit, and all of them end with the same solution after the same number of moves |
| MirTS in the 48 new instances | the runs of MirTS with seed 1 in `data/runs_one_thread_new.csv`, in their first 8 s | The improvements are the same in the 48 runs (27,965 improvements) |
| MirTS-GPU in the 180 instances | one run of each instance in `data/runs_card_published.csv` and `data/runs_card_new.csv`, stopped at one of its improvements | The profit after the same number of moves is the same in the 180 runs |
| Complete runs | ten runs of each of the four files above, repeated with the data of their row | The profit is that of the file in the 40 runs |
| MirTS against MirTS-GPU | the 180 instances with the same seed, 64 trajectories and 2,048 moves of each trajectory | The result files are the same, apart from the times, in the 180 instances |
| Threads | MirTS with 1, 4 and 16 threads in 11 instances | The result files are the same, apart from the times, in the 11 instances |
| Speed of MirTS-GPU | 10 s in 16 new instances | 97% of the moves per second of the study, on average |
| Speed of MirTS | 4 s in 4 instances, twice | 100% of the moves per second of the program of the study, on average |
| Other instances | 16 generated instances, with 1 to 7,300 items | The profit and the weight of every solution are correct. In the 6 instances with at most 7 items, the solution is optimal |

The image has kernels for the compute capabilities 7, 8, 9, 10 and 12, compiled from the same source. The graphics card of these tests has
compute capability 12.
