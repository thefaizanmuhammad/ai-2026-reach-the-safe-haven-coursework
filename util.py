"""
util.py
-------
Small helpers for the Maze Runner projects.

You do NOT need to edit this file. You will mostly need raiseNotDefined.
"""

import inspect


class NotImplementedYet(Exception):
    """Raised by functions that the student still has to implement."""


def raiseNotDefined():
    """Call this in functions you have not implemented yet."""
    caller = inspect.stack()[1]
    raise NotImplementedYet(
        "Method not implemented: %s (line %d of %s)"
        % (caller.function, caller.lineno, caller.filename)
    )
