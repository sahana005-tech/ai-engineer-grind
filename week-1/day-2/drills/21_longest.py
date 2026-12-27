"""
Longest
Week 1 · Day 2 · Lesson drill: Looping tools: enumerate, zip, sorted with key, min/max

Problem:
    Return the longest word (ties: the first one).
"""

def longest(words):
    return max(words,key=len)
    pass


if __name__ == "__main__":
    # example 1
    _got = longest(['hi', 'hello', 'hey', 'world'])
    assert _got == 'hello', f"example 1: got {_got!r}"

    print("longest.py: all 1 examples pass")
