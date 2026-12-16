"""
run.py
------
Runs value iteration on grid worlds and shows what it computed.

    python run.py -a value -g camp -i 5                # value iteration, 5 iterations
    python run.py -a value -g camp -i 100 -q           # ... and show the Q-values
    python run.py -a value -g camp -r -0.4             # living reward -0.4
    python run.py -a value -g ridge --answer 3b        # your Q3 parameters
    python run.py -a value -g camp -k 10 --watch 1     # follow the policy for 10 episodes
    python run.py -a manual -g camp                    # play it yourself
    python run.py -a value -g run -i 3                 # the cave MDP of the handout
    python run.py --list                               # the grids

Run python run.py -h for all options.
"""

import argparse
import sys
import time

import agents
import display
import gridworld
import mdp as mdpModule
import util

AGENTS = ('value', 'random', 'manual')


def parseArgs(argv):
    p = argparse.ArgumentParser(description="Plan with value iteration in grid worlds.")
    p.add_argument('-a', '--agent', choices=AGENTS, default='value')
    p.add_argument('-g', '--grid', default='camp', help="a grid (see --list), or 'run' for the cave MDP")
    p.add_argument('-d', '--discount', type=float, default=0.9, help="discount gamma (default 0.9)")
    p.add_argument('-n', '--noise', type=float, default=0.2, help="probability of slipping (default 0.2)")
    p.add_argument('-r', '--living-reward', type=float, default=0.0, help="reward of every move (default 0)")
    p.add_argument('-i', '--iterations', type=int, default=100,
                   help="value iteration iterations (default 100)")
    p.add_argument('-k', '--episodes', type=int, default=None,
                   help="episodes to run with the policy (default 0; 100 for -a random)")
    p.add_argument('--seed', type=int, default=0, help="random seed (default 0)")
    p.add_argument('-q', '--qvalues', action='store_true', help="show the Q-values")
    p.add_argument('--answer', metavar='3X', help="use your parameters from analysis.py, e.g. 3b")
    p.add_argument('--watch', type=int, default=0, metavar='N', help="print the last N episodes step by step")
    p.add_argument('--list', action='store_true', help="list the grids")
    return p.parse_args(argv)


def describe(args):
    return 'discount %g, noise %g, living reward %g' % (args.discount, args.noise, args.living_reward)


def showPlan(m, agent, args, title):
    if isinstance(m, gridworld.Gridworld):
        print(display.valuesText(m, agent.getValue, agent.getPolicy, title))
        if args.qvalues:
            print(display.qValuesText(m, agent.getQValue, 'Q-values:'))
    else:
        print(title)
        for s in m.getStates():
            line = '  %-8s V = %8.4f' % (s, agent.getValue(s))
            if not m.isTerminal(s):
                line += '   policy: %-6s' % agent.getPolicy(s)
                if args.qvalues:
                    line += '   ' + ', '.join('Q(%s) = %.4f' % (a, agent.getQValue(s, a))
                                             for a in m.getPossibleActions(s))
            else:
                line += '   (terminal)'
            print(line)


class FixedPolicyAgent:
    """Follows a fixed policy (a function state -> action)."""

    def __init__(self, policyFn):
        self.policyFn = policyFn

    def getAction(self, state):
        return self.policyFn(state)


def runEpisode(agent, env, discount, maxSteps=1000):
    """Plays one episode; returns (discounted return, list of steps)."""
    state = env.reset()
    total, factor, steps = 0.0, 1.0, []
    while not env.isTerminal(state) and len(steps) < maxSteps:
        action = agent.getAction(state)
        nextState, reward = env.doAction(action)
        steps.append((state, action, nextState, reward))
        total += factor * reward
        factor *= discount
        state = nextState
    return total, steps


def runEpisodes(agent, env, m, args, n, label):
    returns = []
    watchFrom = n - args.watch
    t0 = time.perf_counter()
    for i in range(n):
        g, steps = runEpisode(agent, env, args.discount)
        returns.append(g)
        if i >= watchFrom:
            watch(m, steps, i + 1, g)
    if n:
        print('%s: %d episodes, average return %.3f (%.2f s)'
              % (label, n, util_mean(returns), time.perf_counter() - t0))
    return returns


def util_mean(xs):
    return sum(xs) / float(len(xs)) if xs else 0.0


def watch(m, steps, number, g):
    print('\nEpisode %d:' % number)
    for state, action, nxt, reward in steps:
        if isinstance(m, gridworld.Gridworld):
            print(display.positionText(m, state))
        print('%s: %s -> %s, reward %g\n' % (state, action, nxt, reward))
    print('Return: %.3f' % g)


def manual(m, args):
    env = mdpModule.Environment(m, args.seed)
    keys = {'n': 'north', 'e': 'east', 's': 'south', 'w': 'west'}
    state = env.reset()
    total, factor = 0.0, 1.0
    print('Type n, e, s or w and press Enter (q to quit). You slip with probability %g.' % args.noise)
    while not env.isTerminal(state):
        if isinstance(m, gridworld.Gridworld):
            print(display.positionText(m, state))
        legal = env.getPossibleActions(state)
        key = input('%s, action? ' % (state,)).strip().lower()
        if key == 'q':
            return
        action = keys.get(key[:1], key)
        if action not in legal:
            print('legal actions: %s' % ', '.join(legal))
            continue
        state, reward = env.doAction(action)
        total += factor * reward
        factor *= args.discount
        print('-> %s, reward %g' % (state, reward))
    print('The episode is over. Discounted return: %.3f' % total)


def main(argv=None):
    args = parseArgs(argv if argv is not None else sys.argv[1:])
    if args.list:
        print('%-8s %s' % ('run', 'the cave MDP of the handout (not a grid)'))
        for name, (desc, _) in gridworld.LAYOUTS.items():
            print('%-8s %s' % (name, desc))
        return
    if args.answer:
        import analysis
        fn = getattr(analysis, 'question' + args.answer.lower(), None)
        if fn is None:
            sys.exit('analysis.py has no question%s' % args.answer.lower())
        args.discount, args.noise, args.living_reward = fn()
        if None in (args.discount, args.noise, args.living_reward):
            sys.exit('question%s does not return three numbers yet' % args.answer.lower())
    if args.grid == 'run':
        m = mdpModule.runMDP()
    elif args.grid in gridworld.LAYOUTS:
        m = gridworld.Gridworld(args.grid, args.noise, args.living_reward)
    else:
        sys.exit('unknown grid %r (see --list)' % args.grid)
    if args.agent == 'manual':
        manual(m, args)
        return
    episodes = args.episodes if args.episodes is not None else 0
    env = mdpModule.Environment(m, args.seed)
    print('Grid: %s, %s' % (args.grid, describe(args)))

    if args.agent == 'value':
        t0 = time.perf_counter()
        agent = agents.ValueIterationAgent(m, args.discount, args.iterations)
        showPlan(m, agent, args, 'Values after %d iterations of value iteration (%.2f s):'
                 % (args.iterations, time.perf_counter() - t0))
    elif args.agent == 'random':
        rng = env.rng
        agent = FixedPolicyAgent(lambda s: rng.choice(m.getPossibleActions(s)))
        episodes = episodes or 100
    if episodes:
        if args.agent == 'value':
            agent = FixedPolicyAgent(agent.getPolicy)
        runEpisodes(agent, env, m, args, episodes, 'Following the policy')


if __name__ == '__main__':
    try:
        main()
    except util.NotImplementedYet as e:
        sys.exit(str(e))
