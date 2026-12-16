"""
examples.py
-----------
Runs your code on the small worked examples of the handout and compares the
results with the answers worked out by hand.

    python examples.py            # all examples
    python examples.py value      # only one part: qvalues, value

These are only a first check: passing them does not mean that you will get
full marks, but failing them means that something is wrong. Build more
examples of your own.
"""

import sys

import agents as A
import gridworld
import mdp
import util

# The cave MDP of the handout (mdp.runMDP): states cave, desert, haven, cranks.
RUN = mdp.runMDP()
CAMP = gridworld.Gridworld('camp')          # noise 0.2, living reward 0

failures = 0
missing = 0


def check(what, got, expected, tol=1e-6):
    global failures
    ok = close(got, expected, tol)
    if not ok:
        failures += 1
    print('  %-4s %-58s %s' % ('ok' if ok else 'XX', what,
                               fmt(got) if ok else 'got %s, expected %s' % (fmt(got), fmt(expected))))


def close(a, b, tol):
    if isinstance(b, float):
        return isinstance(a, (int, float)) and abs(a - b) <= tol
    if isinstance(b, (list, tuple)):
        return isinstance(a, (list, tuple)) and len(a) == len(b) and all(close(x, y, tol) for x, y in zip(a, b))
    if isinstance(b, dict):
        return isinstance(a, dict) and set(a) == set(b) and all(close(a[k], b[k], tol) for k in b)
    return a == b


def fmt(x):
    if isinstance(x, float):
        return '%.6g' % x
    if isinstance(x, (list, tuple)):
        return '[' + ', '.join(fmt(v) for v in x) + ']'
    if isinstance(x, dict):
        return '{' + ', '.join('%s: %s' % (k, fmt(v)) for k, v in x.items()) + '}'
    return repr(x)


def qvalues():
    V = {'cave': 0.0, 'desert': 6.0, 'haven': 0.0, 'cranks': 0.0}
    check('computeQValue(cave, run) with V(desert) = 6', A.computeQValue(RUN, V, 'cave', 'run', 0.9), 5.4)
    check('computeQValue(desert, run) = 0.8 * 10 + 0.2 * (-10)',
          A.computeQValue(RUN, V, 'desert', 'run', 0.9), 6.0)
    check('computeQValue(cave, rest) = 1 + 0.9 * 0', A.computeQValue(RUN, V, 'cave', 'rest', 0.9), 1.0)
    zeros = {s: 0.0 for s in CAMP.getStates()}
    check('camp: computeQValue((0, 2), east), all values 0',
          A.computeQValue(CAMP, zeros, (0, 2), 'east', 0.9), 0.8)


def value():
    for it, values, policy in ((1, [1.0, 6.0], ['run', 'run']), (2, [5.4, 6.0], ['rest', 'run']),
                               (3, [5.86, 6.0], ['rest', 'run'])):
        a = A.ValueIterationAgent(RUN, 0.9, it)
        check('cave MDP, %d iteration(s): V(cave), V(desert)' % it, [a.getValue('cave'), a.getValue('desert')],
              values)
        check('cave MDP, %d iteration(s): policy(cave), policy(desert)' % it,
              [a.getPolicy('cave'), a.getPolicy('desert')], policy)
    a = A.ValueIterationAgent(RUN, 0.9, 100)
    check('cave MDP, 100 iterations: V(cave)', a.getValue('cave'), 9.999849157487802)
    check('cave MDP, 100 iterations: Q(desert, back) = 0.9 V(cave)', a.getQValue('desert', 'back'), 0.9 * 9.999849157487802)
    check('cave MDP, 100 iterations: policy', [a.getPolicy('cave'), a.getPolicy('desert')], ['rest', 'back'])
    check('cave MDP, terminal state: policy(haven)', a.getPolicy('haven'), None)
    a = A.ValueIterationAgent(RUN, 0.5, 100)
    check('cave MDP, discount 0.5: V(cave), policy(cave)', [a.getValue('cave'), a.getPolicy('cave')],
          [3.0, 'run'])
    a = A.ValueIterationAgent(CAMP, 0.9, 1)
    check('camp, 1 iteration: V((0, 2))', a.getValue((0, 2)), 0.8)
    check('camp, 1 iteration: policy((0, 0)) (a tie: north first)', a.getPolicy((0, 0)), 'north')
    a = A.ValueIterationAgent(CAMP, 0.9, 100)
    check('camp, 100 iterations: V(start)', a.getValue((2, 0)), 0.5452044039791614)
    check('camp, 100 iterations: policies of the bottom row',
          [a.getPolicy((2, c)) for c in range(4)], ['north', 'west', 'north', 'west'])


PARTS = [('qvalues', 'Q1 Q-values', qvalues), ('value', 'Q2 value iteration', value)]


def main():
    wanted = sys.argv[1:]
    for key, title, fn in PARTS:
        if wanted and key not in wanted:
            continue
        print(title)
        try:
            fn()
        except util.NotImplementedYet as e:
            global missing
            missing += 1
            print('  --   not implemented yet (%s)' % str(e).split(' (')[0])
        except Exception as e:
            global failures
            failures += 1
            print('  XX   your code raised %s: %s' % (type(e).__name__, e))
    if failures:
        print('\n%d example(s) do not match.' % failures)
    elif missing:
        print('\nEverything you have implemented so far matches (%d part(s) not implemented yet).' % missing)
    else:
        print('\nAll examples match.')


if __name__ == '__main__':
    main()
