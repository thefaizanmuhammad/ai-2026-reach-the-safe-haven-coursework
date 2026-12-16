"""Checks beyond the supplied worked examples."""
import unittest

import analysis
from agents import ValueIterationAgent
from gridworld import Gridworld, MOVES
from mdp import runMDP


class PlanningTests(unittest.TestCase):
    def test_zero_rounds(self):
        agent = ValueIterationAgent(runMDP(), iterations=0)
        self.assertEqual(agent.values, dict.fromkeys(agent.mdp.getStates(), 0.0))
        self.assertIsNone(agent.getPolicy('haven'))

    def test_batch_update_and_first_tie(self):
        grid = Gridworld('+1 . .', noise=0)
        agent = ValueIterationAgent(grid, iterations=1)
        self.assertEqual(agent.getValue((0, 2)), 0)
        self.assertEqual(agent.getValue((0, 1)), 1)
        self.assertEqual(agent.getPolicy((0, 2)), 'west')
        self.assertEqual(ValueIterationAgent(grid, iterations=0).getPolicy((0, 2)), 'north')

    def test_handout_values(self):
        for name, discount, reward, expected in [
            ('camp', 0.9, 0, 0.55), ('camp', 1, -0.04, 0.71), ('glade', 0.9, 0, 0.97)
        ]:
            grid = Gridworld(name, livingReward=reward)
            agent = ValueIterationAgent(grid, discount)
            self.assertEqual(round(agent.getValue(grid.getStartState()), 2), expected)

    def test_ridge_routes(self):
        # Plan with noise, then follow intended moves without random slips.
        for question, target, risky in [
            (analysis.question3a, -10, False), (analysis.question3b, 2, True),
            (analysis.question3c, 10, False), (analysis.question3d, 10, True),
            (analysis.question3e, None, False)
        ]:
            with self.subTest(question=question.__name__):
                discount, noise, reward = question()
                grid = Gridworld('ridge', noise, reward)
                agent = ValueIterationAgent(grid, discount)
                state = grid.getStartState()
                seen = set()
                edge = False
                while state not in seen and not grid.isTerminal(state):
                    seen.add(state)
                    dr, dc = MOVES[agent.getPolicy(state)]
                    dest = state[0] + dr, state[1] + dc
                    if dest in grid.getStates():
                        state = dest
                    edge |= state[0] == grid.getStartState()[0]
                self.assertEqual(grid.terminals.get(state), target)
                self.assertEqual(edge, risky)
                if target == -10:
                    self.assertEqual(len(seen), 1)
                if target is None:
                    self.assertEqual(noise, 0)


if __name__ == '__main__':
    unittest.main()
