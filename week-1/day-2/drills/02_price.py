"""
Price
Week 1 · Day 2 · Lesson drill: Dictionaries: create and read

Problem:
    Write price(menu, item) that returns the price, or 0 if the item isn't on the menu. Don't use if.
"""

def price(menu, item):
    return menu.get(item,0)
    
    
    pass


if __name__ == "__main__":
    # example 1
    _got = price({'tea': 20, 'coffee': 40}, 'tea')
    assert _got == 20, f"example 1: got {_got!r}"

    # example 2
    _got = price({'tea': 20}, 'juice')
    assert _got == 0, f"example 2: got {_got!r}"

    print("price.py: all 2 examples pass")
