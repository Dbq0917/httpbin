# -*- coding: utf-8 -*-

"""
httpbin.utils
~~~~~~~~~~~~~~~

Utility functions.
"""

import random
import bisect


def weighted_choice(choices, rng=None):
    """Returns a value from choices chosen by weighted random selection

    choices should be a list of (value, weight) tuples.

    eg. weighted_choice([('val1', 5), ('val2', 0.3), ('val3', 1)])

    Entries with a zero or negative weight are never selected. Pass a
    ``random.Random`` instance as ``rng`` for a reproducible, request-local
    draw that does not touch the process-wide random generator.
    """
    if rng is None:
        rng = random

    positive = [(value, weight) for value, weight in choices if weight > 0]
    if not positive:
        raise ValueError("weighted_choice requires at least one positive weight")

    values, weights = zip(*positive)
    total = 0
    cum_weights = []
    for w in weights:
        total += w
        cum_weights.append(total)
    x = rng.uniform(0, total)
    i = bisect.bisect(cum_weights, x)
    if i >= len(values):
        i = len(values) - 1
    return values[i]
