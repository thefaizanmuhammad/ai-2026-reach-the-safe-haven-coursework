"""
mdp.py
------
The interface of a Markov decision process (MDP), a small MDP written out as a
table, and an Environment that lets an agent act in an MDP one step at a time
(run.py uses it to play episodes).

You do NOT need to edit this file, but read it: your code in agents.py uses
these methods.
"""

import random


class MDP:
    """
    A Markov decision process. A state can be anything hashable (a grid cell
    (row, col), a string, ...). Every MDP in this project has these methods:
    """

    def getStates(self):
        """All the states, terminal states included, in a fixed order."""
        raise NotImplementedError

    def getStartState(self):
        """The state the agent starts in."""
        raise NotImplementedError

    def getPossibleActions(self, state):
        """
        The legal actions in a state, as a list, in a fixed order. A TERMINAL
        state has no actions: this returns [].
        """
        raise NotImplementedError

    def isTerminal(self, state):
        """True if the state is terminal (getPossibleActions(state) == [])."""
        return len(self.getPossibleActions(state)) == 0

    def getTransitionStatesAndProbs(self, state, action):
        """
        The possible outcomes of doing 'action' in 'state': a list of pairs
        (nextState, probability), i.e. T(state, action, nextState). Only
        outcomes with a probability above 0 are listed; the probabilities add
        up to 1.
        """
        raise NotImplementedError

    def getReward(self, state, action, nextState):
        """R(state, action, nextState): the reward for this transition."""
        raise NotImplementedError


class TableMDP(MDP):
    """
    A small MDP given as a table:

        {state: {action: [(nextState, probability, reward), ...], ...}, ...}

    States that have no actions (or that only appear as next states) are
    terminal.
    """

    def __init__(self, table, start):
        self.table = table
        self.start = start
        self.states = []
        for s, actions in table.items():
            self._add(s)
            for outcomes in actions.values():
                for nxt, _, _ in outcomes:
                    self._add(nxt)

    def _add(self, s):
        if s not in self.states:
            self.states.append(s)

    def getStates(self):
        return list(self.states)

    def getStartState(self):
        return self.start

    def getPossibleActions(self, state):
        return list(self.table.get(state, {}))

    def getTransitionStatesAndProbs(self, state, action):
        return [(nxt, p) for nxt, p, _ in self.table[state][action] if p > 0]

    def getReward(self, state, action, nextState):
        for nxt, _, r in self.table[state][action]:
            if nxt == nextState:
                return r
        return 0.0


def runMDP():
    """
    The worked example of the handout: Thomas is in a cave. He can 'rest'
    (reward 1, he stays in the cave) or 'run' into the desert. From the desert,
    'run' reaches the Safe Haven (+10) with probability 0.8, but runs into
    Cranks (-10) with probability 0.2; 'back' returns to the cave.
    """
    return TableMDP({
        'cave': {'rest': [('cave', 1.0, 1.0)],
                 'run': [('desert', 1.0, 0.0)]},
        'desert': {'run': [('haven', 0.8, 10.0), ('cranks', 0.2, -10.0)],
                   'back': [('cave', 1.0, 0.0)]},
    }, 'cave')


class Environment:
    """
    Lets an agent act in an MDP without seeing its transition probabilities
    or rewards: the agent only sees what happens. run.py uses it to play
    episodes (and to let you play with -a manual).

        env = Environment(mdp, seed=1)
        state = env.reset()                      # back to the start state
        nextState, reward = env.doAction('north')
    """

    def __init__(self, mdp, seed=None):
        self.mdp = mdp
        self.rng = random.Random(seed)
        self.state = mdp.getStartState()

    def reset(self):
        """Starts a new episode; returns the start state."""
        self.state = self.mdp.getStartState()
        return self.state

    def getCurrentState(self):
        return self.state

    def getPossibleActions(self, state):
        return self.mdp.getPossibleActions(state)

    def isTerminal(self, state):
        return self.mdp.isTerminal(state)

    def doAction(self, action):
        """
        Does 'action' in the current state. The outcome is drawn at random
        from the MDP's transition probabilities. Returns (nextState, reward)
        and moves to nextState.
        """
        state = self.state
        if action not in self.mdp.getPossibleActions(state):
            raise ValueError("action %r is not legal in state %r" % (action, state))
        outcomes = self.mdp.getTransitionStatesAndProbs(state, action)
        x = self.rng.random()
        total = 0.0
        nextState = outcomes[-1][0]
        for s, p in outcomes:
            total += p
            if x < total:
                nextState = s
                break
        reward = self.mdp.getReward(state, action, nextState)
        self.state = nextState
        return nextState, reward
