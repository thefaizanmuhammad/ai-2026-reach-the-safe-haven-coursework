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
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    return discount, noise, livingReward


def question3b():
    """Thomas goes to the close Berg (+2) by the RISKY route along the edge."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    return discount, noise, livingReward


def question3c():
    """Thomas goes to the far Safe Haven (+10) by the SAFE route."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    return discount, noise, livingReward


def question3d():
    """Thomas goes to the far Safe Haven (+10) by the RISKY route along the edge."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    return discount, noise, livingReward


def question3e():
    """Thomas never reaches any terminal cell: he stays out in the Scorch forever."""
    discount = None
    noise = None
    livingReward = None
    "*** YOUR CODE HERE ***"
    return discount, noise, livingReward
