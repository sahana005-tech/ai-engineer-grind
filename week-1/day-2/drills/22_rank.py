"""
Rank
Week 1 · Day 2 · Lesson drill: Looping tools: enumerate, zip, sorted with key, min/max

Problem:
    Sort (name, score) pairs by score high→low, then name A→Z.
"""

def rank(pairs):
    return sorted(pairs, key=lambda p: (-p[1], p[0]))
    pass


if __name__ == "__main__":
    # example 1
    _got = rank([('b', 5), ('a', 5), ('c', 9)])
    assert _got == [('c', 9), ('a', 5), ('b', 5)], f"example 1: got {_got!r}"

    print("rank.py: all 1 examples pass")
