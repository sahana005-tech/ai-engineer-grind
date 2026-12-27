"""
Passed
Week 1 · Day 2 · Lesson drill: Dict and set comprehensions, generator expressions

Problem:
    Keep only the students with score ≥ cutoff, as a dict.
"""

def passed(scores, cutoff):
    return{n:s for n,s in scores.items() if s>=cutoff}
    pass


if __name__ == "__main__":
    # example 1
    _got = passed({'a': 72, 'b': 40}, 50)
    assert _got == {'a': 72}, f"example 1: got {_got!r}"

    print("passed.py: all 1 examples pass")
