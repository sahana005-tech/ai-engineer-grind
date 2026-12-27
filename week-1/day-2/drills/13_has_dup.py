"""
Has dup
Week 1 · Day 2 · Lesson drill: Sets: unique items, instant membership

Problem:
    Return True if any value appears twice. One line.
"""

def has_dup(xs):
    return len(set(xs)) != len(xs)
    pass


if __name__ == "__main__":
    # example 1
    _got = has_dup([1, 2, 3, 1])
    assert _got == True, f"example 1: got {_got!r}"

    # example 2
    _got = has_dup([1, 2])
    assert _got == False, f"example 2: got {_got!r}"

    print("has_dup.py: all 2 examples pass")
