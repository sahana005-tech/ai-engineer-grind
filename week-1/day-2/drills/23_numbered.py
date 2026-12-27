"""
Numbered
Week 1 · Day 2 · Lesson drill: Looping tools: enumerate, zip, sorted with key, min/max

Problem:
    Return ['1. a', '2. b'] style strings for a list of items.
"""

def numbered(items):
    return [f'{i}. {x}' for i, x in enumerate(items, start=1)]
    pass


if __name__ == "__main__":
    # example 1
    _got = numbered(['a', 'b'])
    assert _got == ['1. a', '2. b'], f"example 1: got {_got!r}"

    print("numbered.py: all 1 examples pass")
