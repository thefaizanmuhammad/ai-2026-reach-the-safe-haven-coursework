"""
analysis.py
-----------
THE MAZE RUNNER - Mini Project 4: Reinforcement learning

Q3: choose the parameters of the 'ridge' grid so that the optimal policy makes
Thomas behave as described. Each function returns three numbers:

    (discount, noise, livingReward)

with 0 < discount <= 1 and 0 <= noise <= 1. 

    .    .    .    .    .    .    .
    .    #    .    +2   #    .    .       +2   the Berg (close)
    .    #    .    .    .    .    +10     +10  the Safe Haven (far)
    S    .    .    .    .    .    .       the bottom row of open cells is the
   -10  -10  -10  -10  -10  -10  -10      canyon EDGE; -10 is the canyon

A route is RISKY if it walks along the edge row (any edge cell after the
start), and SAFE if it never does.

Try your answers with:   python run.py -a value -g ridge --answer 3a
"""


def question3a():
    """Thomas jumps into the canyon (any -10) as fast as he can: life out here is so bad
    that ending it now is better than anything else."""
    # Another step costs more than falling.
    return 0.9, 0.0, -20.0


def question3b():
    """Thomas goes to the close Berg (+2) by the RISKY route along the edge."""
    # Heavy discounting favors the nearby exit.
    return 0.3, 0.0, 0.0


def question3c():
    """Thomas goes to the far Safe Haven (+10) by the SAFE route."""
    # Slipping into the canyon makes the detour worthwhile.
    return 0.9, 0.2, 0.0


def question3d():
    """Thomas goes to the far Safe Haven (+10) by the RISKY route along the edge."""
    # Without slips the shortest path to +10 is reliable.
    return 0.9, 0.0, 0.0


def question3e():
    """Thomas never reaches any terminal cell: he stays out in the Scorch forever."""
    # Continuing earns 2 per turn, worth 20 over an infinite horizon.
    return 0.9, 0.0, 2.0
