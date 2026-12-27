"""
Count
Week 1 · Day 2 · Lesson drill: Two patterns you'll write forever: count and group

Problem:
    Count each character in s using a plain dict (no Counter).
"""

def count_chars(s):
    d={}
    for c in s:
        d[c]=d.get(c,0)+1
    return d
        
    pass


if __name__ == "__main__":
    # example 1
    _got = count_chars('banana')
    assert _got == {'b': 1, 'a': 3, 'n': 2}, f"example 1: got {_got!r}"

    # example 2
    _got = count_chars('')
    assert _got == {}, f"example 2: got {_got!r}"

    print("count.py: all 2 examples pass")
