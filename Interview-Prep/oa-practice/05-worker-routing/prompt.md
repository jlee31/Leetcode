# Worker Request Routing (Stripe OA style)

> Source: [skillcopilotai.com — Stripe OA questions, Question 3](https://skillcopilotai.com/interview-questions/stripe-oa-questions#question-3-worker-request-routing).
> This is a practice version of a Stripe OA problem, not a copy of the
> official one.

Read from stdin, write to stdout.

Route sessions to workers. Each worker has a fixed capacity. Every worker
starts **online** with no sessions.

## Input

The first line is `w q`. The next `w` lines are `worker capacity`, with
distinct worker IDs. The last `q` lines are commands.

## Commands

| Command | Behavior |
|---|---|
| `CONNECT session` | If the session is already active, leave it on its current worker. Otherwise pick an **online** worker with spare capacity, choosing the one with the **fewest active sessions**. Break ties by **ASCII lexicographic worker ID**, not by capacity or utilization percentage. If no worker qualifies, ignore the request. |
| `DISCONNECT session` | Remove an active session. Unknown sessions do nothing. |
| `DOWN worker` | Take a known worker offline and **drop all of its sessions**. Dropped sessions are not moved anywhere. A second `DOWN` has no extra effect. |
| `UP worker` | Bring a known worker back online. It does **not** get its dropped sessions back. `UP` on a worker that is already online changes nothing. |

- `UP` and `DOWN` with an unknown worker ID are ignored.
- A dropped or disconnected session ID can connect again.
- Worker capacities never change.

## Output

Print one `session worker` line per active session, in **ASCII
lexicographic** session order. Print `EMPTY` if there are none.

## Constraints

- At most 100 workers and 20,000 commands. Capacities are 0 to 20,000.
- Command syntax is always valid.
- An ID is 1 to 32 ASCII letters, digits, underscores, or hyphens. IDs are
  **case-sensitive**.

## Sample

Input:
```
2 7
a 1
b 2
CONNECT s1
CONNECT s2
CONNECT s3
DOWN b
CONNECT s2
UP b
CONNECT s2
```

Output:
```
s1 a
s2 b
```

- `s1` goes to `a`, since both workers have 0 sessions and `a` < `b`.
- `s2` goes to `b`, since `a` is full. `s3` also goes to `b`.
- `DOWN b` drops `s2` and `s3`.
- The next `CONNECT s2` fails: `a` is full and `b` is offline.
- `UP b` does not bring `s3` back. Only `s2` reconnects, because the last
  command asks for it.

## Things to think through before coding

- On `DISCONNECT s1`, how do you know which worker's load to decrease?
- On `DOWN`, is resetting the worker's load to 0 enough? What happens later
  with `CONNECT` on one of the dropped sessions?
- How do you express "fewest sessions, then smallest ID" in a single `min()`?
- Is it safe to delete from a dict while you loop over it?

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes its asserts. Aim for
30 to 40 minutes.
