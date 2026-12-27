"""
Invert
Week 1 · Day 2 · Lesson drill: defaultdict

Problem:
    Invert {key: value} into {value: [keys…]} using defaultdict(list); return a plain dict.
"""

from collections import defaultdict

def invert(d):
    out = defaultdict(list)
    for k, v in d.items():
        out[v].append(k)
    return dict(out)
    pass


if __name__ == "__main__":
    # example 1
    _got = invert({'a': 1, 'b': 2, 'c': 1})
    assert _got == {1: ['a', 'c'], 2: ['b']}, f"example 1: got {_got!r}"

    print("invert.py: all 1 examples pass")
