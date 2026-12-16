"""
display.py
----------
Draws grid worlds as text: values and policies, Q-values, and the runner's
position during an episode. You do NOT need to edit this file.
"""

ARROWS = {'north': '^', 'east': '>', 'south': 'v', 'west': '<', None: ' '}


def _fmt(x, width):
    s = '%.2f' % x
    if len(s) > width:
        s = '%.0f' % x
    return s.rjust(width)


def valuesText(grid, valueFn, policyFn=None, title=None):
    """
    One cell per value: '  0.72 >' is a value of 0.72 with the policy 'east';
    terminal cells are shown as [ +1 ], walls as #####, the start with an S.
    """
    W = 10
    lines = []
    if title:
        lines.append(title)
    border = '+' + '+'.join(['-' * W] * grid.width) + '+'
    lines.append(border)
    for r in range(grid.height):
        row = []
        for c in range(grid.width):
            s = (r, c)
            if s in grid.walls:
                cell = '#' * W
            elif grid.isTerminal(s):
                cell = ('[%+g]' % grid.terminals[s]).center(W)
            else:
                arrow = ARROWS[policyFn(s)] if policyFn else ' '
                mark = 'S' if s == grid.getStartState() else ' '
                cell = mark + _fmt(valueFn(s), W - 3) + ' ' + arrow
            row.append(cell)
        lines.append('|' + '|'.join(row) + '|')
        lines.append(border)
    return '\n'.join(lines)


def qValuesText(grid, qFn, title=None):
    """
    Each cell shows its four Q-values: north on top, west and east in the
    middle, south below. The best action is marked with a *.
    """
    W = 19
    lines = []
    if title:
        lines.append(title)
    border = '+' + '+'.join(['-' * W] * grid.width) + '+'
    lines.append(border)
    for r in range(grid.height):
        top, mid, bot = [], [], []
        for c in range(grid.width):
            s = (r, c)
            if s in grid.walls:
                top.append('#' * W)
                mid.append('#' * W)
                bot.append('#' * W)
                continue
            if grid.isTerminal(s):
                top.append(' ' * W)
                mid.append(('[%+g]' % grid.terminals[s]).center(W))
                bot.append(' ' * W)
                continue
            q = {a: qFn(s, a) for a in grid.getPossibleActions(s)}
            best = max(q, key=lambda a: q[a])

            def f(a):
                return ('*' if a == best else ' ') + _fmt(q[a], 6).strip()
            top.append(f('north').center(W))
            centre = 'S' if s == grid.getStartState() else '.'
            mid.append((f('west').ljust(8) + centre.center(3) + f('east').rjust(8)).center(W))
            bot.append(f('south').center(W))
        for part in (top, mid, bot):
            lines.append('|' + '|'.join(part) + '|')
        lines.append(border)
    return '\n'.join(lines)


def positionText(grid, state):
    """The grid with the runner (T for Thomas) in 'state'."""
    out = []
    for r in range(grid.height):
        row = []
        for c in range(grid.width):
            s = (r, c)
            if s == state:
                row.append('T')
            elif s in grid.walls:
                row.append('#')
            elif grid.isTerminal(s):
                row.append('+' if grid.terminals[s] > 0 else 'x')
            else:
                row.append('.')
        out.append(' '.join(row))
    return '\n'.join(out)
