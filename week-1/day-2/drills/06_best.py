"""
Best
Week 1 · Day 2 · Lesson drill: Looping over a dict

Problem:
    Return the name with the highest score (ties: whichever comes first).
"""

def best(scores):
    return max(scores,key=scores.get)
    pass


if __name__ == "__main__":
    # example 1
    _got = best({'asha': 72, 'ravi': 90, 'bina': 90})
    assert _got == 'ravi', f"example 1: got {_got!r}"

    print("best.py: all 1 examples pass")
