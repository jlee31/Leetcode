"""Usage Billing — fill in solve().  Run: python3 starter.py
Run on real input:  python3 starter.py --stdin < input.txt   (not needed for the asserts)

Don't peek at solution.py until the asserts below pass.
"""

import sys


def solve(data: str) -> str:
    """Take the whole stdin as a string and return the whole stdout as a string
    (lines joined with "\\n", no trailing newline)."""
    # TODO
    # 1. splitlines() and index 0
    
    first = data.splitlines()[0]
    lines = data.splitlines()
    n, allowance, credit = map(int, first.split())
    if n == 0:
        return "EMPTY"
    
    hmap = {} 
    
    for line in lines[1:]:
        name, val = line.split()
        val = int(val)
        if name in hmap:
            hmap[name] += val
        else:
            hmap[name] = val

    for key, val in hmap.items():
        billable = max(0, val - allowance)
        bandcharge = 0
        if billable >= 100:
            remain = billable - 100
            bandcharge += 100 * 5
            if remain >= 900:
                remain2 = remain - 900
                bandcharge += 900 * 3
                bandcharge += remain2
            else:
                bandcharge += remain * 3
        else:
            bandcharge = billable * 5

        charge = max(0, bandcharge - credit)
        hmap[str(key)] = charge

    ret = ""
    for key in sorted(hmap):
        ret += f'{key} {hmap[key]}\n'

    return ret.rstrip("\n")


# ---------- tests ----------

def test_sample():
    data = "5 50 100\na 100\na 100\nb 50\nc 1150\nc 0\n"
    assert solve(data) == "a 550\nb 0\nc 3200"


def test_edge_cases():
    # n = 0 (with or without a trailing newline)
    assert solve("0 10 10\n") == "EMPTY"
    assert solve("0 10 10") == "EMPTY"

    # aggregate first: two 100-unit records, allowance 100 -> 100 billable
    # (per-record allowance would give 0)
    assert solve("2 100 0\nx 100\nx 100\n") == "x 500"

    # band boundaries (allowance 0, credit 0)
    assert solve("1 0 0\na 100\n") == "a 500"
    assert solve("1 0 0\na 101\n") == "a 503"
    assert solve("1 0 0\na 1000\n") == "a 3200"
    assert solve("1 0 0\na 1001\n") == "a 3201"

    # credit bigger than the charge -> floored at 0
    assert solve("1 0 999999\na 5\n") == "a 0"

    # zero-usage account is still printed
    assert solve("1 0 0\nz 0\n") == "z 0"

    # ASCII order + case sensitivity: '-' < '9' < 'B' < '_' < 'a'
    data = "5 0 0\na 1\n_ 1\nB 1\n9 1\n- 1\n"
    assert solve(data) == "- 5\n9 5\nB 5\n_ 5\na 5"
    assert solve("2 0 0\nAcc 1\nacc 1\n") == "Acc 5\nacc 5"

    # big numbers: 1e9 units, no allowance/credit
    # 100*5 + 900*3 + (1e9 - 1000)*1
    assert solve("1 0 0\nbig 1000000000\n") == f"big {500 + 2700 + 10**9 - 1000}"


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        test_sample()
        test_edge_cases()
        print("All checks passed.")
