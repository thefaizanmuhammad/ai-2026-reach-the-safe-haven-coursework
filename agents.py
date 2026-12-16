"""
agents.py
---------
THE MAZE RUNNER - Mini Project 4: Reinforcement learning

This is where you write your planning code (Questions 1 and 2; Q3 is in
analysis.py).

An MDP (see mdp.py) has these methods:
    mdp.getStates()                                   all states, terminal ones included
    mdp.getStartState()
    mdp.getPossibleActions(state)                     [] for a terminal state
    mdp.isTerminal(state)
    mdp.getTransitionStatesAndProbs(state, action)    [(nextState, probability), ...]
    mdp.getReward(state, action, nextState)

Rules that make everybody's answers identical:
  * Values are dictionaries {state: value} with an entry for EVERY state of
    the MDP. A terminal state always has value 0.
  * TIES between actions go to the action that comes FIRST in
    getPossibleActions(state). (For grid worlds: north, east, south, west.)
  * Do not import anything outside the Python standard library.
"""

# ----------------------------------------------------------------------
# Q1: Q-values
# ----------------------------------------------------------------------
def computeQValue(mdp, values, state, action, discount):
    """
    Q1: the Q-value of doing 'action' in 'state' when the values of the
    states are 'values' (a dictionary {state: value}):

        Q(s, a) = sum over (s', p) in getTransitionStatesAndProbs(s, a) of
                  p * (R(s, a, s') + discount * values[s'])
    """
    total = 0.0
    for successor, probability in mdp.getTransitionStatesAndProbs(state, action):
        reward = mdp.getReward(state, action, successor)
        total += probability * (reward + discount * values[successor])
    return total


# ----------------------------------------------------------------------
# Q2: Value iteration
# ----------------------------------------------------------------------
class ValueIterationAgent:
    """
    Q2: plans with value iteration. Everything is computed in __init__, before
    the agent ever moves: it knows the MDP (the transitions and rewards).
    """

    def __init__(self, mdp, discount=0.9, iterations=100):
        self.mdp = mdp
        self.discount = discount
        self.iterations = iterations
        self.values = {s: 0.0 for s in mdp.getStates()}     # V_0
        self.runValueIteration()

    def runValueIteration(self):
        """
        Q2: do self.iterations rounds of value iteration, starting from the
        values V_0 = 0 in self.values:

            V_{k+1}(s) = max over actions a of Q_k(s, a)

        Terminal states stay 0. Each round is a BATCH update: it uses only
        the values of the previous round (build a new dictionary, do not
        change the old one while you are still using it). At the end,
        self.values must hold V_iterations.
        """
        for _ in range(self.iterations):
            # Keep self.values fixed until every state has been evaluated.
            updated = {}
            for state in self.values:
                actions = self.mdp.getPossibleActions(state)
                updated[state] = max(
                    (self.getQValue(state, action) for action in actions),
                    default=0.0,
                )
            self.values = updated

    def getValue(self, state):
        """The value of a state (after value iteration)."""
        return self.values[state]

    def getQValue(self, state, action):
        """Q2: the Q-value of (state, action) computed from self.values."""
        return computeQValue(self.mdp, self.values, state, action, self.discount)

    def getPolicy(self, state):
        """
        Q2: the best action in 'state' according to self.values: the action
        with the highest Q-value (ties: the first in getPossibleActions).
        None for a terminal state.
        """
        actions = self.mdp.getPossibleActions(state)
        # max keeps the first action on ties.
        return max(actions, key=lambda action: self.getQValue(state, action), default=None)

    def getAction(self, state):
        return self.getPolicy(state)
