"""
Only one
Week 1 · Day 2 · Lesson drill: Set algebra

Problem:
    Return the sorted values that appear in exactly one of the two lists.
"""

def only_one(a, b):
    return sorted(set(a) ^ set(b))
    pass


if __name__ == "__main__":
    # example 1
    _got = only_one([1, 2, 3], [2, 3, 4])
    assert _got == [1, 4], f"example 1: got {_got!r}"

    print("only_one.py: all 1 examples pass")
