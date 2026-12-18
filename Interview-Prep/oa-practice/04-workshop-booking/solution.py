"""Workshop Booking — reference solution. Read the *why*, not just the what.

Key ideas:
  1. Four separate pieces of state: capacity per workshop, active count per
     workshop, booking history, and event history. Most bugs come from
     merging two of them.
  2. `seen` (event IDs) and `bookings` (accepted booking IDs) can't be one
     set. Every first event goes in `seen`, even ignored ones. Only
     *successful* bookings go in `bookings`, and they stay there after a
     cancel. A failed BOOK must not be recorded, so it can be retried.
  3. Keep cancelled bookings, just flag them inactive. If you delete them,
     you can no longer reject a reused ID.
  4. Check for a duplicate event first and mark it seen before running the
     command, so an ignored command still uses up its event ID.
"""

import sys


def solve(data: str) -> str:
    lines = data.splitlines()
    if not lines:
        return "EMPTY"
    q = int(lines[0])

    capacity = {}   # workshop -> capacity
    active = {}     # workshop -> active booking count
    bookings = {}   # booking -> [workshop, is_active]  (accepted ones only)
    seen = set()    # event IDs

    for line in lines[1:q + 1]:
        event, op, *args = line.split()
        if event in seen:
            continue
        seen.add(event)

        if op == "CREATE":
            w, cap = args[0], int(args[1])
            if w not in capacity:
                capacity[w] = cap
                active[w] = 0
        elif op == "BOOK":
            b, w = args
            if b not in bookings and w in capacity and active[w] < capacity[w]:
                bookings[b] = [w, True]
                active[w] += 1
        elif op == "CANCEL":
            b = args[0]
            if b in bookings and bookings[b][1]:
                bookings[b][1] = False
                active[bookings[b][0]] -= 1
        elif op == "CAPACITY":
            w, cap = args[0], int(args[1])
            if w in capacity and cap >= active[w]:
                capacity[w] = cap

    if not capacity:
        return "EMPTY"
    return "\n".join(f"{w} {capacity[w]} {active[w]}" for w in sorted(capacity))


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        import starter

        starter.solve = solve
        starter.test_sample()
        starter.test_edge_cases()
        print("All checks passed.")
