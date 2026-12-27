"""
Evens
Week 1 · Day 2 · Lesson drill: List comprehensions

Problem:
    Return the squares of the even numbers in nums, in one comprehension.
"""

def even_squares(nums):
    return[x*x for x in nums if x%2==0]
    pass


if __name__ == "__main__":
    # example 1
    _got = even_squares([1, 2, 3, 4])
    assert _got == [4, 16], f"example 1: got {_got!r}"

    # example 2
    _got = even_squares([])
    assert _got == [], f"example 2: got {_got!r}"

    print("evens.py: all 2 examples pass")
