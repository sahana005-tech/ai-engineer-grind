"""
Anagram
Week 1 · Day 2 · Lesson drill: Counter

Problem:
    Return True if a and b are anagrams.
"""

from collections import Counter

def anagram(a, b):
    return Counter(a)==Counter(b)
    pass


if __name__ == "__main__":
    # example 1
    _got = anagram('listen', 'silent')
    assert _got == True, f"example 1: got {_got!r}"

    # example 2
    _got = anagram('aab', 'abb')
    assert _got == False, f"example 2: got {_got!r}"

    print("anagram.py: all 2 examples pass")
