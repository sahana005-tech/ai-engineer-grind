"""
Restock
Week 1 · Day 2 · Lesson drill: Add, update and remove

Problem:
    Write restock(stock, item, n) that adds n to the item's count (starting from 0 if it's new) and returns the dict.
"""

def restock(stock, item, n):
    stock[item]=stock.get(item,0)+n
    return stock
    pass


if __name__ == "__main__":
    # example 1
    _got = restock({'pen': 5}, 'pen', 3)
    assert _got == {'pen': 8}, f"example 1: got {_got!r}"

    # example 2
    _got = restock({}, 'ink', 2)
    assert _got == {'ink': 2}, f"example 2: got {_got!r}"

    print("restock.py: all 2 examples pass")
