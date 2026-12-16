"""Reproduce report measurements with Python 3.12."""
from agents import ValueIterationAgent
from gridworld import Gridworld
from mdp import runMDP


def measure(name, discount, noise, reward):
    grid = Gridworld(name, noise, reward)
    agent = ValueIterationAgent(grid, discount, 0)
    agent.iterations = 1
    start = grid.getStartState()
    states = grid.getStates()
    policies, values = [], []
    for k in range(201):
        policies.append({s: agent.getPolicy(s) for s in states})
        values.append(agent.values.copy())
        if k < 200:
            agent.runValueIteration()

    stable = next(i for i, p in enumerate(policies)
                  if all(q == p for q in policies[i:]))
    errors = [max(abs(v[s] - values[-1][s]) for s in states) for v in values]
    accurate = next(i for i in range(len(errors)) if max(errors[i:]) <= 0.01)
    positive = next((i for i, v in enumerate(values) if v[start] > 0), None)
    print(name, discount, noise, reward, 'policy', stable, 'accuracy', accurate,
          'positive', positive, 'start', round(values[100][start], 5))
    for row in sorted({r for r, c in states}):
        print(' '.join(str(int(grid.terminals[s])) if s in grid.terminals
                       else policies[-1][s][0].upper() if s in policies[-1] else '#'
                       for s in [(row, c) for c in range(1 + max(c for r, c in states))]))
    if name == 'glade':
        print('Last changes', [s for s in states if policies[stable-1][s] != policies[stable][s]])


if __name__ == '__main__':
    for gamma in (0.1, 0.5, 0.9):
        agent = ValueIterationAgent(runMDP(), gamma)
        print(gamma, agent.getValue('cave'), agent.getPolicy('cave'))
    for params in [(0.9, 0.2, 0), (1, 0.2, -0.04), (1, 0.2, -0.4),
                   (1, 0.2, -2), (0.9, 0.2, 0.1), (1, 0, -0.04)]:
        measure('camp', *params)
    measure('glade', 0.9, 0.2, 0)
