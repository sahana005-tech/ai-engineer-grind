"""
Port
Week 1 · Day 2 · Lesson drill: What can be a key?

Problem:
    Return config['db']['port'], or None if either level is missing. No try/except.
"""

def port(config):
    return config.get("db",{}).get("port")
    pass


if __name__ == "__main__":
    # example 1
    _got = port({'db': {'port': 5432}})
    assert _got == 5432, f"example 1: got {_got!r}"

    # example 2
    _got = port({'db': {}})
    assert _got == None, f"example 2: got {_got!r}"

    # example 3
    _got = port({})
    assert _got == None, f"example 3: got {_got!r}"

    print("port.py: all 3 examples pass")
