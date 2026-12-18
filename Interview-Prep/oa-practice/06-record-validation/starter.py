"""Record Validation — fill in solve().  Run: python3 starter.py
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
        "3 6\n"
        'a,"North, Inc"\n'
        "b,Beta\n"
        "a,Alpha\n"
        "e1,a,100\n"
        "e1,b,900\n"
        "e2,z,200\n"
        "e2,b,40\n"
        "e3,b,-5\n"
        "e3,b,5\n"
    )
    assert solve(data) == "a,Alpha,100\nb,Beta,45"


def test_edge_cases():
    # no valid accounts
    assert solve("0 0\n") == "EMPTY"
    assert solve("0 1\ne1,a,5\n") == "EMPTY"
    assert solve("1 0\nbad id,X\n") == "EMPTY"             # space in ID
    assert solve("1 0\n" + "a" * 33 + ",X\n") == "EMPTY"   # ID too long

    # metadata-only account still printed with 0
    assert solve("1 0\na,Alpha\n") == "a,Alpha,0"

    # labels that need quoting on output: comma, doubled quote
    assert solve('1 0\na,"North, Inc"\n') == 'a,"North, Inc",0'
    assert solve('1 0\na,"Say ""hi"""\n') == 'a,"Say ""hi""",0'

    # empty label is invalid; invalid row doesn't overwrite an earlier valid one
    assert solve("2 0\na,\nb,Beta\n") == "b,Beta,0"
    assert solve("2 0\na,Alpha\na,\n") == "a,Alpha,0"
    assert solve("2 0\na,Alpha\na,B,extra\n") == "a,Alpha,0"

    # metadata is read fully before events: label is the final one
    assert solve("2 1\na,Old\na,New\ne1,a,5\n") == "a,New,5"

    # wrong field count doesn't consume the event ID
    assert solve("1 2\na,A\ne1,a,5,extra\ne1,a,7\n") == "a,A,7"

    # malformed CSV (unclosed quote) is ignored
    assert solve('1 2\na,A\ne1,"a,5\ne1,a,3\n') == "a,A,3"

    # bad amounts: space, sign, decimal, 10 digits, empty, non-ASCII digit
    for amt in [" 5", "+5", "5.0", "1234567890", "", "٣"]:
        assert solve(f"1 1\na,A\ne1,a,{amt}\n") == "a,A,0", amt

    # zero and leading zeros are fine
    assert solve("1 2\na,A\ne1,a,0\ne2,a,007\n") == "a,A,7"

    # don't trim: " a" is not account "a"
    assert solve("1 1\na,A\ne1, a,5\n") == "a,A,0"

    # event IDs are case-sensitive
    assert solve("1 2\na,A\nE1,a,1\ne1,a,2\n") == "a,A,3"

    # wide totals
    assert solve("1 2\na,A\ne1,a,999999999\ne2,a,999999999\n") == "a,A,1999999998"

    # ASCII account order
    assert solve("3 0\nb,x\nB,x\n_,x\n") == "B,x,0\n_,x,0\nb,x,0"


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        test_sample()
        test_edge_cases()
        print("All checks passed.")
