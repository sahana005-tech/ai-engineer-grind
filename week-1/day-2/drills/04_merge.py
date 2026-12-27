"""
Merge
Week 1 · Day 2 · Lesson drill: Add, update and remove

Problem:
    Return a new dict that is base updated with extra, without changing base.
"""

def merged(base, extra):
    return base|extra
    pass


if __name__ == "__main__":
    # example 1
    b = {'a': 1, 'b': 2}
    m = merged(b, {'b': 9, 'c': 3})
    _got = [m, b]
    assert _got == [{'a': 1, 'b': 9, 'c': 3}, {'a': 1, 'b': 2}], f"example 1: got {_got!r}"

    print("merge.py: all 1 examples pass")
