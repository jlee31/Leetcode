# Working Hours Register

Implement a class `WorkHoursRegisterImpl` that tracks contract workers' office
hours. Timestamps are integers. Operations are not necessarily called in
chronological order across different workers (but assume in-order for the
same worker).

## Level 1: Basics

- `add_worker(worker_id: str, position: str, compensation: int) -> bool`
  Returns `True` if added, `False` if the id already exists. Ids and
  positions contain only English letters and spaces.

- `register(worker_id: str, timestamp: int) -> str`
  Toggles state. If the worker is out, it records entry. If they are in, it
  records exit. Both return `"registered"`. An unknown id returns
  `"invalid_request"`. Two calls at the same timestamp are valid and count
  as a zero-duration session.

- `get(worker_id: str) -> int | None`
  Total time across **finished** sessions only (an open session is ignored).
  Returns `None` if the worker does not exist, and `0` if they have no
  finished sessions.

## Level 2: Stats

- `top_n_workers(n: int, position: str) -> list[str]`
  Workers with that position, sorted by total time descending, then id
  alphabetically. Format each entry as `"id(time)"`. If fewer than `n`
  exist, return them all. If none exist, return `[]`.

## Level 3: Overtime and Salary

- `set_overtime_rule(worker_id: str, threshold: int, timestamp: int) -> str`
  Returns `"invalid_request"` for an unknown worker, otherwise `"success"`.
  The rule takes effect on the worker's **next entry**, and the latest call
  overrides earlier pending ones. `get` and `top_n_workers` ignore overtime
  rules.

- `calc_salary(worker_id: str, start_timestamp: int, end_timestamp: int) -> int | None`
  Returns `None` for an unknown worker. Pays only for finished sessions, and
  only the part inside `[start_timestamp, end_timestamp]`. Within each
  session, the first `threshold` units from the **session start** pay
  `compensation * 1` and the rest pay `compensation * 2`, even if the query
  range starts mid-session. With no rule, everything pays `* 1`.

### Level 3 rules (made-up clarifications, NOT from the original OA)

The original wording was ambiguous, so these are the assumptions this drill
uses. If you recall the real problem differently, change them.

1. **A rule persists.** Once a pending rule becomes active at an entry, every
   later session of that worker uses it until a newer pending rule replaces
   it at a later entry. Sessions never revert to "no rule" on their own.
2. **Each session remembers its own threshold**, fixed at the moment of entry.
   A rule set later never changes a session that already started or finished.
3. **Setting a rule while the worker is in a session** does not affect that
   session. It is pending and applies from the next entry.
4. **`timestamp` in `set_overtime_rule` is ignored.** It is accepted but has
   no effect on when the rule applies.
5. **Threshold is per session, never cumulative.** `threshold = 0` makes the
   whole session overtime. A threshold longer than the session makes it all
   regular. Thresholds are never negative.
6. **Clipping:** the session's overlap with the query is
   `[max(start, start_timestamp), min(end, end_timestamp)]`. If that overlap
   is empty or zero-length it pays 0. The regular/overtime boundary stays at
   `session_start + threshold` no matter where the overlap begins.

Worked clipping example: compensation 100, session 50 to 90, threshold 20, so
the boundary is at 70.

| Query range | Overlap | Regular | Overtime | Pay |
|---|---|---|---|---|
| `[0, 1000]` | 50-90 | 20 | 20 | 20x100 + 20x200 = 6000 |
| `[60, 80]` | 60-80 | 10 (60-70) | 10 (70-80) | 10x100 + 10x200 = 3000 |
| `[0, 55]` | 50-55 | 5 | 0 | 500 |
| `[75, 95]` | 75-90 | 0 | 15 | 15x200 = 3000 |
| `[90, 120]` | empty | 0 | 0 | 0 |

## Level 4 (Stretch)

Support consolidating (merging) two worker records after data cleanup,
combining their session histories for salary calculations. The exact
signature was not given — design it yourself. Think about:

- Does the merged worker keep one id and drop the other, or become a new id?
- What happens to `get`/`top_n_workers` afterward for the dropped id?
- Do overtime rules and pending (not-yet-entered) rules need to merge too?
- Can you merge a worker who currently has an open (unfinished) session?

## Example

| Call | Result |
|---|---|
| `add_worker("alice", "Engineer", 100)` | `True` |
| `add_worker("bob", "Manager", 200)` | `True` |
| `register("alice", 10)` | `"registered"` |
| `register("alice", 40)` | `"registered"` (session of 30) |
| `set_overtime_rule("alice", 20, 45)` | `"success"` (active on next entry) |
| `register("alice", 50)` | `"registered"` |
| `register("alice", 90)` | `"registered"` (40 units: 20 regular + 20 overtime) |
| `set_overtime_rule("bob", 25, 55)` | `"success"` |
| `set_overtime_rule("bob", 10, 60)` | `"success"` (overrides the 25) |
| `register("bob", 70)` | `"registered"` |
| `register("bob", 100)` | `"registered"` (30 units: 10 regular + 20 overtime) |
| `register("carol", 5)` | `"invalid_request"` |
| `get("alice")` | `70` |
| `calc_salary("alice", 0, 1000)` | `9000` (30x100 + 20x100 + 20x200) |
| `calc_salary("bob", 0, 1000)` | `10000` (10x200 + 20x400) |

## Things to think through before coding

- What must you store per session so a pending rule does not change a
  session already in progress?
- How do you clip a session to `[start, end]` while keeping the
  regular/overtime boundary at `session_start + threshold`?
- Use `worker_id not in self.workers` for membership checks, not
  `self.workers[worker_id]` (which raises `KeyError`).
- `register` should return `"invalid_request"`, not raise an exception.
- Initialize numeric totals to `0`, not `None`.

## Rules of the drill

Don't look at `solution.py` until `starter.py` passes the checks in its own
`__main__` block (the example table above, encoded as asserts). This is a
timed-OA redo — work it like you're back in the interview.
