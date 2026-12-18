"""WorkHoursRegisterImpl — reference solution. Read the *why*, not just the what."""


class WorkHoursRegisterImpl:
    def __init__(self):
        self.workers = {}
        # per worker:
        # {
        #   "position": str, "compensation": int,
        #   "is_in": bool, "open_start": int | None,
        #   "pending_threshold": int | None,   # set by set_overtime_rule, captured at next entry
        #   "open_threshold": int | None,      # threshold locked in for the CURRENT open session
        #   "sessions": [(start, end, threshold_or_None), ...],
        #   "total_time": int,
        # }

    # ---------- Level 1 ----------

    def add_worker(self, worker_id: str, position: str, compensation: int) -> bool:
        if worker_id in self.workers:
            return False
        self.workers[worker_id] = {
            "position": position,
            "compensation": compensation,
            "is_in": False,
            "open_start": None,
            "pending_threshold": None,
            "open_threshold": None,
            "sessions": [],
            "total_time": 0,
        }
        return True

    def register(self, worker_id: str, timestamp: int) -> str:
        if worker_id not in self.workers:
            return "invalid_request"
        w = self.workers[worker_id]
        if not w["is_in"]:
            # entry: lock in whatever overtime rule is currently pending
            w["is_in"] = True
            w["open_start"] = timestamp
            w["open_threshold"] = w["pending_threshold"]
        else:
            # exit: close the session with the threshold that was active at entry
            start = w["open_start"]
            end = timestamp
            duration = end - start
            w["sessions"].append((start, end, w["open_threshold"]))
            w["total_time"] += duration
            w["is_in"] = False
            w["open_start"] = None
            w["open_threshold"] = None
        return "registered"

    def get(self, worker_id: str):
        if worker_id not in self.workers:
            return None
        return self.workers[worker_id]["total_time"]

    # ---------- Level 2 ----------

    def top_n_workers(self, n: int, position: str) -> list:
        matches = [
            (wid, w["total_time"])
            for wid, w in self.workers.items()
            if w["position"] == position
        ]
        matches.sort(key=lambda item: (-item[1], item[0]))
        return [f"{wid}({time})" for wid, time in matches[:n]]

    # ---------- Level 3 ----------

    def set_overtime_rule(self, worker_id: str, threshold: int, timestamp: int) -> str:
        if worker_id not in self.workers:
            return "invalid_request"
        # timestamp is informational only here — rules apply on the next
        # *entry* regardless of the timestamp value, and calls for the same
        # worker are assumed to arrive in order.
        self.workers[worker_id]["pending_threshold"] = threshold
        return "success"

    def calc_salary(self, worker_id: str, start_timestamp: int, end_timestamp: int):
        if worker_id not in self.workers:
            return None
        w = self.workers[worker_id]
        comp = w["compensation"]
        total = 0
        for start, end, threshold in w["sessions"]:
            clip_start = max(start, start_timestamp)
            clip_end = min(end, end_timestamp)
            if clip_start >= clip_end:
                continue
            if threshold is None:
                total += (clip_end - clip_start) * comp
                continue
            boundary = start + threshold  # regular/overtime split, anchored to session start
            reg_end = min(clip_end, boundary)
            if reg_end > clip_start:
                total += (reg_end - clip_start) * comp
            ot_start = max(clip_start, boundary)
            if clip_end > ot_start:
                total += (clip_end - ot_start) * comp * 2
        return total

    # ---------- Level 4 (stretch) ----------

    def merge_workers(self, keep_id: str, absorb_id: str) -> str:
        """Merge absorb_id's session history into keep_id; absorb_id is removed.

        Design choices made here (reasonable alternatives exist):
        - keep_id's position/compensation win; absorb_id must not have an
          open session (can't merge mid-shift) or this returns "invalid_request".
        - Sessions from both are combined and total_time summed.
        - keep_id's pending/open overtime threshold is kept as-is; absorb_id's
          pending rule is discarded since it no longer has an identity to
          take effect on.
        """
        if keep_id not in self.workers or absorb_id not in self.workers:
            return "invalid_request"
        if self.workers[absorb_id]["is_in"]:
            return "invalid_request"
        keep = self.workers[keep_id]
        absorb = self.workers[absorb_id]
        keep["sessions"].extend(absorb["sessions"])
        keep["total_time"] += absorb["total_time"]
        del self.workers[absorb_id]
        return "success"


if __name__ == "__main__":
    reg = WorkHoursRegisterImpl()

    assert reg.add_worker("alice", "Engineer", 100) is True
    assert reg.add_worker("bob", "Manager", 200) is True
    assert reg.add_worker("alice", "Engineer", 999) is False

    assert reg.register("alice", 10) == "registered"
    assert reg.register("alice", 40) == "registered"

    assert reg.set_overtime_rule("alice", 20, 45) == "success"

    assert reg.register("alice", 50) == "registered"
    assert reg.register("alice", 90) == "registered"

    assert reg.set_overtime_rule("bob", 25, 55) == "success"
    assert reg.set_overtime_rule("bob", 10, 60) == "success"

    assert reg.register("bob", 70) == "registered"
    assert reg.register("bob", 100) == "registered"

    assert reg.register("carol", 5) == "invalid_request"

    assert reg.get("alice") == 70
    assert reg.get("bob") == 30
    assert reg.get("carol") is None

    assert reg.calc_salary("alice", 0, 1000) == 9000
    assert reg.calc_salary("bob", 0, 1000) == 10000
    assert reg.calc_salary("carol", 0, 1000) is None

    assert reg.register("bob", 200) == "registered"
    assert reg.get("bob") == 30
    assert reg.calc_salary("bob", 0, 1000) == 10000

    reg.add_worker("dave", "Engineer", 50)
    assert reg.register("dave", 0) == "registered"
    assert reg.register("dave", 200) == "registered"
    assert reg.top_n_workers(5, "Engineer") == ["dave(200)", "alice(70)"]
    assert reg.top_n_workers(1, "Engineer") == ["dave(200)"]
    assert reg.top_n_workers(5, "Nonexistent") == []

    print("All checks passed.")
