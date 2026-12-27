"""
Missing
Week 1 · Day 2 · Lesson drill: Set algebra

Problem:
    Return the sorted list of skills in need that are not in have.
"""

def missing(need, have):
    return sorted(set(need)-set(have))
    pass


if __name__ == "__main__":
    # example 1
    _got = missing(['sql', 'git', 'python'], ['git'])
    assert _got == ['python', 'sql'], f"example 1: got {_got!r}"

    # example 2
    _got = missing([], ['x'])
    assert _got == [], f"example 2: got {_got!r}"

    print("missing.py: all 2 examples pass")
