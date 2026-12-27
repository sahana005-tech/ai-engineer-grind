"""
Any neg
Week 1 · Day 2 · Lesson drill: Dict and set comprehensions, generator expressions

Problem:
    Return True if any number is negative, using any and a generator expression.
"""

def any_negative(nums):
    return any(x<0 for x in nums)
    pass


if __name__ == "__main__":
    # example 1
    _got = any_negative([1, -2])
    assert _got == True, f"example 1: got {_got!r}"

    # example 2
    _got = any_negative([1, 2])
    assert _got == False, f"example 2: got {_got!r}"

    print("any_neg.py: all 2 examples pass")
