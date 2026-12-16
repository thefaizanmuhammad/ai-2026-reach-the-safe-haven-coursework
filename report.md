# When is running worth it?

## Two choices in the cave

Resting earns 1 immediately and leaves Thomas in the cave. Repeating that choice gives a geometric series. Running earns 0 on the first move. If Thomas runs again from the desert, the expected reward is 0.8(10) + 0.2(-10) = 6, received one move later.
```text
Rest forever     1 + g + g^2 + ... = 1 / (1 - g)
Run twice        0 + g(6) = 6g
```

Here g is the discount, with 0 <= g < 1. At g = 1 the undiscounted sum for resting grows without bound. If Thomas can turn back after running, the desert also offers g times the cave value. A round trip back to the cave earns nothing for two turns, so it cannot improve on resting there.

## The decision changes twice

Running wins when 6g(1 - g) > 1. Solving the quadratic gives (3 - sqrt(3))/6 < g < (3 + sqrt(3))/6, approximately 0.2113 to 0.7887. At either boundary the two plans tie. The first listed action is rest.
```text
Discount     Rest forever     Run twice     V100(cave)    Action
0.10              1.1111          0.60         1.1111    rest
0.50              2.0000          3.00         3.0000    run
0.90             10.0000          5.40         9.9998    rest
```

At 0.10 the one-turn delay makes even a reward of 6 worth less than a single rest. At 0.50 the delay is tolerable and the stream of future rests is worth only 2. At 0.90 repeated rests become valuable enough to outweigh the trip.

## How to reproduce the comparison

Run the command below with discounts 0.1, 0.5 and 0.9. The table uses 100 batch updates. At 0.9 the small gap from 10 comes from stopping after a finite number of updates.
```text
py -3.12 run.py -a value -g run -d 0.5
```

# How the route changes

## Camp policies

Read each grid from top to bottom, with rows separated by /. N, E, S and W are moves. The wall is # and the two exits are + and -. The start is the first cell of the last row. Each move earns the living reward, including the move into an exit.
```text
Cost/reward   g   Noise   Policy grid          Stable   Within 0.01
    0.00     0.9   0.2    EEE+ / N#N- / NWNW       9        11
   -0.04     1.0   0.2    EEE+ / N#N- / NWWW      12        15
   -0.40     1.0   0.2    EEE+ / N#N- / NENW       3         9
   -2.00     1.0   0.2    EEE+ / N#E- / EEEN       4        12
   +0.10     0.9   0.2    EEE+ / N#W- / NWWS       8        26
   -0.04     1.0   0.0    EEE+ / N#N- / NENW       3         5
```

At -0.04 the bottom row sends Thomas west to the safer left column. At -0.40 the detour costs enough to justify going north beside the negative exit. At -2.00 the bottom row heads east toward the negative exit because saving even one move offsets the difference between the two exits.

At +0.10, staying alive pays. The bottom-right action points into the boundary to avoid moving directly toward -1. With noise removed at -0.04, Thomas can safely pass beside -1. Five moves from the start earn 1 - 5(0.04) = 0.80.

## When the decisions settle

Iteration 0 starts with zero values. Stable means the first policy that stays unchanged through round 200. The last column uses the first round from which every value stays within 0.01 of its round-200 estimate. Action rankings can settle while all estimates still rise. At +0.10 the policy settles 18 rounds before the values meet the tolerance.

## Glade and the delay at the start

The start first becomes positive at round 18. A shortest successful route goes east 2, south 2, east 2, north 2, east 4 and south 6. Each batch update carries the exit reward back one move. Until then, the start can avoid losses but cannot yet see a positive return.

The last policy change occurs at round 23 at row 6, column 4, counting from zero. Its safe route takes 24 moves via the left side. The policy looks one step ahead, so it can choose the rewarding direction using a neighbor's round-23 value. The start value reaches 0.97442 by round 100.
