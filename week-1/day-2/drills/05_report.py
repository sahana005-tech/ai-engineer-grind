"""
Report
Week 1 · Day 2 · Lesson drill: Looping over a dict

Problem:
    Return a list of strings 'name=score' for every pair, in the dict's order.
"""

def report(scores):
    return [f"{k}={v}" for k,v in scores.items()]
    pass


if __name__ == "__main__":
    # example 1
    _got = report({'asha': 72, 'ravi': 40})
    assert _got == ['asha=72', 'ravi=40'], f"example 1: got {_got!r}"

    # example 2
    _got = report({})
    assert _got == [], f"example 2: got {_got!r}"

    print("report.py: all 2 examples pass")
