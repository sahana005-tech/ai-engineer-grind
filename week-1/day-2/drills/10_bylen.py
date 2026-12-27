"""
Bylen
Week 1 · Day 2 · Lesson drill: Two patterns you'll write forever: count and group

Problem:
    Group words by length: ['hi', 'yo', 'cat'] → {2: ['hi', 'yo'], 3: ['cat']}.
"""

def by_length(words):
    group={}
    for w in words:
        group.setdefault(len(w),[]).append(w)
    
    return group
    pass


if __name__ == "__main__":
    # example 1
    _got = by_length(['hi', 'yo', 'cat'])
    assert _got == {2: ['hi', 'yo'], 3: ['cat']}, f"example 1: got {_got!r}"

    # example 2
    _got = by_length([])
    assert _got == {}, f"example 2: got {_got!r}"

    print("bylen.py: all 2 examples pass")
