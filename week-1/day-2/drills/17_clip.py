"""
Clip
Week 1 · Day 2 · Lesson drill: List comprehensions

Problem:
    Replace every negative number with 0, keeping the rest.
"""

def clip(nums):
    return[0 if x<0 else x for x in nums]
    pass


if __name__ == "__main__":
    # example 1
    _got = clip([3, -1, 4, -5])
    assert _got == [3, 0, 4, 0], f"example 1: got {_got!r}"

    print("clip.py: all 1 examples pass")
