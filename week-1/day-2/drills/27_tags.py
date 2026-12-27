"""
Tags
Week 1 · Day 2 · Lesson drill: defaultdict

Problem:
    Given (post, tag) pairs, return {tag: sorted list of posts} without duplicates.
"""

from collections import defaultdict

def by_tag(pairs):
     g = defaultdict(set)
     for post, tag in pairs:
         
         g[tag].add(post)
     return {t: sorted(ps) for t, ps in g.items()}
     pass


if __name__ == "__main__":
    # example 1
    _got = by_tag([('p1', 'ai'), ('p2', 'ai'), ('p1', 'ai'), ('p3', 'sec')])
    assert _got == {'ai': ['p1', 'p2'], 'sec': ['p3']}, f"example 1: got {_got!r}"

    print("tags.py: all 1 examples pass")
