"""Usage Billing — reference solution. Read the *why*, not just the what.

Key ideas:
  1. Aggregate first. The allowance and credit are per account per batch, so
     sum units per account before doing anything else. Applying them per
     record is the main trap in this problem.
  2. Progressive bands are a walk over (band_size, rate) pairs. Take
     min(remaining, size) units at each rate. The last band is unbounded.
  3. Python's default str sort compares code points, which is ASCII order
     for this character set. Don't lowercase. IDs are case-sensitive.
  4. Read with split() instead of line by line. It handles a missing
     trailing newline, blank lines, and n = 0 with no extra code.
  (In C++ the max charge is about 1e9 cents, which fits in an int32 but only
   barely. Use long long anyway, as the prompt says.)
"""

import sys
from collections import defaultdict

BANDS = [(100, 5), (900, 3), (float("inf"), 1)]  # (units in band, cents/unit)


def band_charge(units):
    total = 0
    for size, rate in BANDS:
        take = min(units, size)
        total += take * rate
        units -= take
        if units == 0:
            break
    return total


def solve(data: str) -> str:
    tokens = data.split()
    n, allowance, credit = int(tokens[0]), int(tokens[1]), int(tokens[2])
    if n == 0:
        return "EMPTY"

    usage = defaultdict(int)
    for i in range(n):
        account = tokens[3 + 2 * i]
        units = int(tokens[4 + 2 * i])
        usage[account] += units

    out = []
    for account in sorted(usage):
        billable = max(0, usage[account] - allowance)
        charge = max(0, band_charge(billable) - credit)
        out.append(f"{account} {charge}")
    return "\n".join(out)


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        import starter

        starter.solve = solve
        starter.test_sample()
        starter.test_edge_cases()
        print("All checks passed.")
