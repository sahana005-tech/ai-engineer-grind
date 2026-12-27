"""
Seen at
Week 1 · Day 2 · Lesson drill: Two patterns you'll write forever: count and group

Problem:
    Return a dict mapping each value to the index where it first appears.
"""

def first_index(xs):
    where={}
    for i,x in enumerate(xs):
       if x not in where:
           where[x]=i
    return where
    pass


if __name__ == "__main__":
    # example 1
    _got = first_index(['a', 'b', 'a', 'c'])
    assert _got == {'a': 0, 'b': 1, 'c': 3}, f"example 1: got {_got!r}"

    print("seen_at.py: all 1 examples pass")
