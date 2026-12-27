"""
Dedupe
Week 1 · Day 2 · Lesson drill: Sets: unique items, instant membership

Problem:
    Return the items of xs without duplicates, keeping their first-seen order.
"""

def dedupe(xs):
    return(list(dict.fromkeys(xs)))
    
    pass


if __name__ == "__main__":
    # example 1
    _got = dedupe([3, 1, 3, 2, 1])
    assert _got == [3, 1, 2], f"example 1: got {_got!r}"

    # example 2
    _got = dedupe([])
    assert _got == [], f"example 2: got {_got!r}"

    print("dedupe.py: all 2 examples pass")
