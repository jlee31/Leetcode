"""Record Validation — reference solution. Read the *why*, not just the what.

Key ideas:
  1. Split the work into steps: parse the CSV, validate the row, join to an
     account, then dedup the event ID. Each step can reject the row before
     the next one runs.
  2. Use the csv module, not str.split(","), which breaks "North, Inc".
     `strict=True` raises an error on a bad quote instead of guessing.
  3. Validate before you mark an event ID as seen. If you mark it first, an
     invalid row blocks a later valid row with the same ID.
  4. Check digits with a regex. "[0-9]" only matches ASCII, while
     str.isdigit() also accepts things like "٣". The {1,9} also handles the
     length rule.
  5. Write the output with csv.writer so labels are quoted only when needed.
"""

import csv
import io
import re
import sys

ID_RE = re.compile(r"[A-Za-z0-9_-]{1,32}")
AMOUNT_RE = re.compile(r"[0-9]{1,9}")


def parse_row(line, size):
    try:
        row = next(csv.reader([line], strict=True))
    except (csv.Error, StopIteration):
        return None
    return row if len(row) == size else None


def solve(data: str) -> str:
    lines = data.splitlines()
    m, n = map(int, lines[0].split())

    labels = {}
    for line in lines[1:m + 1]:
        row = parse_row(line, 2)
        if row and ID_RE.fullmatch(row[0]) and row[1]:
            labels[row[0]] = row[1]

    totals = dict.fromkeys(labels, 0)
    seen = set()
    start = m + 1
    for line in lines[start:start + n]:
        row = parse_row(line, 3)
        if not row:
            continue
        event, account, amount = row
        if not ID_RE.fullmatch(event) or account not in labels or not AMOUNT_RE.fullmatch(amount):
            continue
        if event in seen:
            continue
        seen.add(event)
        totals[account] += int(amount)

    if not labels:
        return "EMPTY"
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    for account in sorted(labels):
        writer.writerow([account, labels[account], totals[account]])
    return out.getvalue().rstrip("\n")


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        import starter

        starter.solve = solve
        starter.test_sample()
        starter.test_edge_cases()
        print("All checks passed.")
