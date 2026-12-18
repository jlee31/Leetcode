"""Worker Routing — reference solution. Read the *why*, not just the what.

Key ideas:
  1. `sessions` maps session -> worker. You need that link to decrease the
     right worker's load on DISCONNECT. It also lets you skip a CONNECT for a
     session that is already active.
  2. `min(candidates, key=lambda w: (load[w], w))` compares tuples left to
     right: lowest load first, then smallest ID. That covers both rules in one
     line.
  3. DOWN must remove the sessions from `sessions` too, not just set
     load = 0. If it doesn't, a dropped session still looks active, its
     reconnect is skipped, and a later DISCONNECT lowers a load that's
     already 0.
  4. Build the list of sessions to drop first, then delete them. Deleting
     from a dict while looping over it raises RuntimeError.
  (Scanning all workers on each CONNECT is fine with at most 100 workers. For
   much bigger inputs, keep a set of sessions per worker so DOWN only touches
   that worker's sessions.)
"""

import sys


def solve(data: str) -> str:
    lines = data.splitlines()
    w_count, q = map(int, lines[0].split())

    capacity, load, online = {}, {}, {}
    for line in lines[1:w_count + 1]:
        w, cap = line.split()
        capacity[w] = int(cap)
        load[w] = 0
        online[w] = True

    sessions = {}  # session -> worker
    start = w_count + 1
    for line in lines[start:start + q]:
        op, name = line.split()
        if op == "CONNECT":
            if name in sessions:
                continue
            candidates = [w for w in capacity if online[w] and load[w] < capacity[w]]
            if candidates:
                w = min(candidates, key=lambda w: (load[w], w))
                sessions[name] = w
                load[w] += 1
        elif op == "DISCONNECT":
            w = sessions.pop(name, None)
            if w is not None:
                load[w] -= 1
        elif op == "DOWN" and name in capacity:
            online[name] = False
            for s in [s for s, w in sessions.items() if w == name]:
                del sessions[s]
            load[name] = 0
        elif op == "UP" and name in capacity:
            online[name] = True

    if not sessions:
        return "EMPTY"
    return "\n".join(f"{s} {sessions[s]}" for s in sorted(sessions))


if __name__ == "__main__":
    if "--stdin" in sys.argv:
        print(solve(sys.stdin.read()))
    else:
        import starter

        starter.solve = solve
        starter.test_sample()
        starter.test_edge_cases()
        print("All checks passed.")
