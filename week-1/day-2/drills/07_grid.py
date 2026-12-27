"""
Grid
Week 1 · Day 2 · Lesson drill: What can be a key?

Problem:
    Make a dict seats mapping the (row, col) tuples (0, 0) and (0, 1) to 'A1' and 'A2'.
"""

seats = {(0,0):"A1",(0,1):"A2"}
seats


if __name__ == "__main__":
    # example 1
    _got = seats[(0, 1)]
    assert _got == 'A2', f"example 1: got {_got!r}"

    # example 2
    _got = len(seats)
    assert _got == 2, f"example 2: got {_got!r}"

    print("grid.py: all 2 examples pass")
