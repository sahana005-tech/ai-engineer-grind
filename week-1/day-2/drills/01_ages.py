"""
Ages
Week 1 · Day 2 · Lesson drill: Dictionaries: create and read

Problem:
    Build a dict ages from names = ['asha', 'ravi'] and years = [25, 30] in one line, using zip.
"""

names = ['asha', 'ravi']
years = [25, 30]
ages = dict(zip(names,years))


if __name__ == "__main__":
    # example 1
    _got = ages
    assert _got == {'asha': 25, 'ravi': 30}, f"example 1: got {_got!r}"

    print("ages.py: all 1 examples pass")
