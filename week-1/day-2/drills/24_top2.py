"""
Top2
Week 1 · Day 2 · Lesson drill: Counter

Problem:
    Return the 2 most common words as a list of words (Counter's tie order is fine).
"""

from collections import Counter

def top2(text):
    return [w for w, n in Counter(text.split()).most_common(2)]
    pass


if __name__ == "__main__":
    # example 1
    _got = top2('a b a c b a')
    assert _got == ['a', 'b'], f"example 1: got {_got!r}"

    print("top2.py: all 1 examples pass")
