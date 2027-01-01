# Reach the Safe Haven

AI mini project 04 explores how uncertain movement, time costs and discounting affect a route through a grid. The planner uses Python 3.12 and the standard library.

## Run from PowerShell

```powershell
py -3.12 examples.py
py -3.12 -m unittest -v
py -3.12 run.py -a value -g run -i 3
py -3.12 run.py -a value -g ridge --answer 3c
py -3.12 experiments.py
```

The instructor examples check the Bellman calculation and value iteration. The additional tests check boundary cases, reference values and all five Ridge routes. Change 3c to 3a through 3e to inspect a different policy.

## Reproduce the cave decision

Use the same 100 updates for each discount so the only difference is how much the planner values future rewards.

```powershell
foreach ($discount in '0.1', '0.5', '0.9') {
    py -3.12 run.py -a value -g run -d $discount -i 100
}
```

The expected starting actions are **rest**, **run**, then **rest**. The [worked derivation](report.md#the-decision-changes-twice) explains both switches. The [PDF report](report.pdf) also covers the grid policies.

## Reading the results

Each round in agents.py reads the previous values and writes a fresh dictionary. The policy looks one move ahead using the completed dictionary. Ties keep the first legal action.

The parameters in analysis.py control the preferred exit and exposure to the canyon. Tests trace the intended moves. A noisy simulated episode can deviate from that path.

The report uses the output of experiments.py. Iteration 0 is the initial zero table. The policy column gives the first iteration whose policy stays unchanged through iteration 200. Accuracy uses the largest absolute error across states relative to iteration 200.
