"""
gridworld.py
------------
Grid worlds: MDPs on a grid of cells.

A state is a cell (row, col); row 0 is the top row, col 0 the left column.
The actions are 'north', 'east', 'south' and 'west' (always in this order).
Moves are noisy: the runner goes in the intended direction with probability
1 - noise, and slips to each of the two perpendicular directions with
probability noise / 2. A move into a wall or off the grid leaves the runner
where it is.

A cell with a number is TERMINAL: entering it ends the episode and earns the
number. Every move also earns the living reward (usually 0 or negative):

    R(s, a, s') = livingReward + (the number in s', if s' is terminal)

You do NOT need to edit this file.
"""

from mdp import MDP

ACTIONS = ('north', 'east', 'south', 'west')
MOVES = {'north': (-1, 0), 'east': (0, 1), 'south': (1, 0), 'west': (0, -1)}
PERPENDICULAR = {'north': ('east', 'west'), 'south': ('east', 'west'),
                 'east': ('north', 'south'), 'west': ('north', 'south')}

# '.' an open cell, '#' a wall, 'S' the start, a number a terminal cell.
LAYOUTS = {
    'camp': ("Russell & Norvig's 4 x 3 world: the Right Arm's camp (+1) and a Griever (-1)", """
        .   .   .   +1
        .   #   .   -1
        S   .   .   .
    """),
    'ridge': ("Q3: a close Berg (+2), the far Safe Haven (+10) and the Crank canyon (-10)", """
        .    .    .    .    .    .    .
        .    #    .    +2   #    .    .
        .    #    .    .    .    .    +10
        S    .    .    .    .    .    .
        -10  -10  -10  -10  -10  -10  -10
    """),
    'glade': ("a maze with Griever holes (-10) and the way out (+10)", """
        S    .   .    #    .    .    .    .    .
        #    #   .    #    .    #    #    #    .
        .    .   .    .    .    .    -10  .    .
        .    #   #    #    #    #    .    #    .
        .    .   .    -10  .    .    .    #    .
        #    #   .    #    #    #    .    #    .
        -10  .   .    .    .    #    .    .    +10
    """),
}


class Gridworld(MDP):

    def __init__(self, layout, noise=0.2, livingReward=0.0):
        """layout: the name of a layout in LAYOUTS, or the layout text itself."""
        if layout in LAYOUTS:
            self.name = layout
            text = LAYOUTS[layout][1]
        else:
            self.name = 'custom'
            text = layout
        self.noise = float(noise)
        self.livingReward = float(livingReward)
        rows = [line.split() for line in text.strip().splitlines() if line.strip()]
        self.height, self.width = len(rows), max(len(r) for r in rows)
        self.walls = set()
        self.terminals = {}
        self.start = None
        self.states = []
        for r, row in enumerate(rows):
            for c in range(self.width):
                tok = row[c] if c < len(row) else '#'
                if tok == '#':
                    self.walls.add((r, c))
                    continue
                if tok == 'S':
                    self.start = (r, c)
                elif tok != '.':
                    self.terminals[(r, c)] = float(tok)
                self.states.append((r, c))
        if self.start is None:
            self.start = next(s for s in self.states if s not in self.terminals)

    # --- the MDP interface -------------------------------------------------
    def getStates(self):
        return list(self.states)

    def getStartState(self):
        return self.start

    def getPossibleActions(self, state):
        if state in self.terminals:
            return []
        return list(ACTIONS)

    def isTerminal(self, state):
        return state in self.terminals

    def getTransitionStatesAndProbs(self, state, action):
        if state in self.terminals:
            return []
        outcomes = [(action, 1.0 - self.noise)] + [(d, self.noise / 2.0) for d in PERPENDICULAR[action]]
        result = []
        for direction, p in outcomes:
            if p <= 0:
                continue
            nxt = self.move(state, direction)
            for i, (s, q) in enumerate(result):
                if s == nxt:
                    result[i] = (s, q + p)
                    break
            else:
                result.append((nxt, p))
        return result

    def getReward(self, state, action, nextState):
        return self.livingReward + self.terminals.get(nextState, 0.0)

    # --- helpers -------------------------------------------------------------
    def move(self, state, direction):
        """The cell reached by moving one step in 'direction' (no noise)."""
        dr, dc = MOVES[direction]
        r, c = state[0] + dr, state[1] + dc
        if not (0 <= r < self.height and 0 <= c < self.width) or (r, c) in self.walls:
            return state
        return (r, c)
