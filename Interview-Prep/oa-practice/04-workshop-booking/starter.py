"""Workshop Booking — fill in solve().  Run: python3 starter.py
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
        "10\n"
        "e1 CREATE art 2\n"
        "e2 BOOK b1 art\n"
        "e3 BOOK b2 art\n"
        "e4 CAPACITY art 1\n"
        "e5 CANCEL b1\n"
        "e5 BOOK b3 art\n"
        "e6 BOOK b3 art\n"
        "e7 CANCEL b1\n"
        "e8 BOOK b1 art\n"
        "e9 CAPACITY art 3\n"
    )
    assert solve(data) == "art 3 2"


def test_edge_cases():
    # nothing created
    assert solve("0\n") == "EMPTY"
    assert solve("0") == "EMPTY"
    assert solve("2\ne1 BOOK b1 w\ne2 CANCEL b1\n") == "EMPTY"

    # capacity 0 -> nothing can be booked
    assert solve("2\ne1 CREATE w 0\ne2 BOOK b1 w\n") == "w 0 0"

    # duplicate CREATE is ignored (capacity stays 5)
    assert solve("2\ne1 CREATE w 5\ne2 CREATE w 1\n") == "w 5 0"

    # failed BOOK doesn't reserve the booking ID -> a NEW event can retry it.
    # but the failed event's ID (e1) is used up, so repeating e1 does nothing.
    data = "4\ne1 BOOK b1 w\ne2 CREATE w 1\ne1 BOOK b1 w\ne3 BOOK b1 w\n"
    assert solve(data) == "w 1 1"

    # cancel twice -> place freed once; cancelled ID can't be booked again
    data = "5\ne1 CREATE w 2\ne2 BOOK b1 w\ne3 CANCEL b1\ne4 CANCEL b1\ne5 BOOK b1 w\n"
    assert solve(data) == "w 2 0"

    # capacity reduced to exactly the active count -> accepted
    data = "4\ne1 CREATE w 3\ne2 BOOK b1 w\ne3 BOOK b2 w\ne4 CAPACITY w 2\n"
    assert solve(data) == "w 2 2"

    # CAPACITY on an unknown workshop does nothing (and doesn't create it)
    assert solve("1\ne1 CAPACITY w 4\n") == "EMPTY"

    # an accepted booking ID can't be reused for a different workshop
    data = "4\ne1 CREATE x 1\ne2 CREATE y 1\ne3 BOOK b1 x\ne4 BOOK b1 y\n"
    assert solve(data) == "x 1 1\ny 1 0"

    # full workshop: BOOK fails, then after a cancel a new booking fits
    data = "5\ne1 CREATE w 1\ne2 BOOK b1 w\ne3 BOOK b2 w\ne4 CANCEL b1\ne5 BOOK b2 w\n"
    assert solve(data) == "w 1 1"

    # ASCII order + case sensitivity: 'B' < '_' < 'b'
    data = "3\ne1 CREATE b 1\ne2 CREATE B 1\ne3 CREATE _ 1\n"
    assert solve(data) == "B 1 0\n_ 1 0\nb 1 0"


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        test_sample()
        test_edge_cases()
        print("All checks passed.")
