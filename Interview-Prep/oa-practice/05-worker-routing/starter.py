"""Worker Routing — fill in solve().  Run: python3 starter.py
Run on real input:  python3 starter.py --stdin < input.txt   (not needed for the asserts)

Don't peek at solution.py until the asserts below pass.
"""

import sys


def solve(data: str) -> str:
    """Take the whole stdin as a string and return the whole stdout as a string
    (lines joined with "\\n", no trailing newline)."""
    # TODO

    pass


# ---------- tests ----------

def test_sample():
    data = (
        "2 7\n"
        "a 1\n"
        "b 2\n"
        "CONNECT s1\n"
        "CONNECT s2\n"
        "CONNECT s3\n"
        "DOWN b\n"
        "CONNECT s2\n"
        "UP b\n"
        "CONNECT s2\n"
    )
    assert solve(data) == "s1 a\ns2 b"


def test_edge_cases():
    # no commands
    assert solve("1 0\na 1\n") == "EMPTY"

    # capacity 0 worker never gets a session
    assert solve("1 1\na 0\nCONNECT s1\n") == "EMPTY"

    # tie on load -> smallest ID wins, NOT biggest capacity
    assert solve("2 1\nb 5\na 1\nCONNECT s1\n") == "s1 a"

    # least loaded beats smaller ID
    data = "2 3\na 5\nb 5\nCONNECT s1\nCONNECT s2\nCONNECT s3\n"
    assert solve(data) == "s1 a\ns2 b\ns3 a"

    # CONNECT on an already-active session doesn't move it or add load
    data = "2 4\na 5\nb 5\nCONNECT s1\nCONNECT s1\nCONNECT s2\nCONNECT s3\n"
    assert solve(data) == "s1 a\ns2 b\ns3 a"

    # unknown DISCONNECT / DOWN / UP are ignored
    data = "1 4\na 1\nDISCONNECT zz\nDOWN nope\nUP nope\nCONNECT s1\n"
    assert solve(data) == "s1 a"

    # everyone full -> request ignored
    assert solve("1 2\na 1\nCONNECT s1\nCONNECT s2\n") == "s1 a"

    # DISCONNECT frees a slot
    assert solve("1 3\na 1\nCONNECT s1\nDISCONNECT s1\nCONNECT s2\n") == "s2 a"

    # repeated DOWN, then UP: dropped sessions are NOT restored
    assert solve("1 4\na 2\nCONNECT s1\nDOWN a\nDOWN a\nUP a\n") == "EMPTY"

    # after DOWN+UP the load really is back to 0 (capacity 1 -> exactly one fits)
    data = "1 5\na 1\nCONNECT s1\nDOWN a\nUP a\nCONNECT s2\nCONNECT s3\n"
    assert solve(data) == "s2 a"

    # a dropped session can reconnect, and lands on whoever is best now
    data = "2 4\na 5\nb 5\nCONNECT s1\nDOWN a\nCONNECT s1\nCONNECT s2\n"
    assert solve(data) == "s1 b\ns2 b"

    # DISCONNECT on a dropped session must not touch any load
    data = "1 5\na 1\nCONNECT s1\nDOWN a\nDISCONNECT s1\nUP a\nCONNECT s2\n"
    assert solve(data) == "s2 a"

    # ASCII order of sessions + case sensitivity
    data = "1 3\na 9\nCONNECT x\nCONNECT X\nCONNECT _\n"
    assert solve(data) == "X a\n_ a\nx a"


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        test_sample()
        test_edge_cases()
        print("All checks passed.")
