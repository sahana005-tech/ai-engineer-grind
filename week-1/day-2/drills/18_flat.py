"""
Flat
Week 1 · Day 2 · Lesson drill: List comprehensions

Problem:
    Flatten a list of lists one level: [[1, 2], [3], []] → [1, 2, 3].
"""

def flat(rows):
    return [x for row in rows for x in row]
    pass


if __name__ == "__main__":
    # example 1
    _got = flat([[1, 2], [3], []])
    assert _got == [1, 2, 3], f"example 1: got {_got!r}"

    print("flat.py: all 1 examples pass")
