"""WorkHoursRegisterImpl — fill in the TODOs.  Run: python3 starter.py

Don't peek at solution.py until the asserts below pass.
"""


class WorkHoursRegisterImpl:
    def __init__(self):
        # TODO: pick your per-worker storage. Per worker you'll need at least:
        #   position, compensation, in/out state, the currently-open session's
        #   start (if any), a running total of finished time, the finished
        #   session history (each with the overtime threshold that applied to
        #   IT specifically), and any pending overtime threshold waiting for
        #   the next entry.
        self.workers = {}


    # ---------- Level 1 ----------

    def add_worker(self, worker_id: str, position: str, compensation: int) -> bool:
        # TODO

        if worker_id in self.workers:
            return False

        self.workers[worker_id] = {
            "position": position,
            "comp": compensation,
            "open_start": None,
            "into_work": False,
            "start_time": None,
            "total": 0,
            "sessions": [],
            "pending_threshold": None,
            "threshold": None,
        }

        return True
    

    def register(self, worker_id, timestamp):
        if worker_id not in self.workers:
            return "invalid_request"
        w = self.workers[worker_id]
        if w["open_start"] is not None:
            w["sessions"].append((w["open_start"], timestamp))
            w["total"] += timestamp - w["open_start"]
            w["open_start"] = None
        else:
            w["open_start"] = timestamp
        return "registered"

    def get(self, worker_id):
        if worker_id not in self.workers:
            return None
        return self.workers[worker_id]["total"]

    # ---------- Level 2 ----------

    def top_n_workers(self, n: int, position: str) -> list:
        tmp = []
        for wid, worker in self.workers.items():
            if worker["position"] == position:
                tmp.append((wid, worker["total"])) # worker_id, worker total

        tmp.sort(key=lambda item: (-item[1], item[0]))

        return [f"{wid}({time})" for wid, time in tmp[:n]]

    # ---------- Level 3 ----------

    def set_overtime_rule(self, worker_id: str, threshold: int, timestamp: int) -> str:
        if worker_id not in self.workers:
            return "invalid_request"



        return "success"

    def calc_salary(self, worker_id: str, start_timestamp: int, end_timestamp: int):
        ...  # TODO

    # ---------- Level 4 (stretch) ----------

    # TODO: design + implement a merge/consolidate method. Signature is up to
    # you — think through the questions in prompt.md first.


def test_level_1():
    reg = WorkHoursRegisterImpl()

    assert reg.add_worker("alice", "Engineer", 100) is True
    assert reg.add_worker("bob", "Manager", 200) is True
    assert reg.add_worker("alice", "Engineer", 999) is False  # duplicate id

    assert reg.register("alice", 10) == "registered"
    assert reg.register("alice", 40) == "registered"  # session of 30
    assert reg.register("alice", 50) == "registered"
    assert reg.register("alice", 90) == "registered"  # session of 40

    assert reg.register("bob", 70) == "registered"
    assert reg.register("bob", 100) == "registered"  # session of 30

    assert reg.register("carol", 5) == "invalid_request"

    assert reg.get("alice") == 70
    assert reg.get("bob") == 30
    assert reg.get("carol") is None

    # open session should not count toward get()
    assert reg.register("bob", 200) == "registered"  # entry, still open
    assert reg.get("bob") == 30


def test_level_2():
    reg = WorkHoursRegisterImpl()
    reg.add_worker("alice", "Engineer", 100)
    reg.add_worker("bob", "Manager", 200)
    reg.add_worker("dave", "Engineer", 50)

    reg.register("alice", 10)
    reg.register("alice", 40)  # 30
    reg.register("alice", 50)
    reg.register("alice", 90)  # +40 = 70
    reg.register("dave", 0)
    reg.register("dave", 200)  # 200

    assert reg.top_n_workers(5, "Engineer") == ["dave(200)", "alice(70)"]
    assert reg.top_n_workers(1, "Engineer") == ["dave(200)"]
    assert reg.top_n_workers(5, "Nonexistent") == []


def test_level_3():
    reg = WorkHoursRegisterImpl()
    reg.add_worker("alice", "Engineer", 100)
    reg.add_worker("bob", "Manager", 200)

    assert reg.register("alice", 10) == "registered"
    assert reg.register("alice", 40) == "registered"  # session of 30, no rule

    assert reg.set_overtime_rule("alice", 20, 45) == "success"  # active on next entry

    assert reg.register("alice", 50) == "registered"
    assert reg.register("alice", 90) == "registered"  # 20 regular + 20 overtime

    assert reg.set_overtime_rule("bob", 25, 55) == "success"
    assert reg.set_overtime_rule("bob", 10, 60) == "success"  # overrides the 25

    assert reg.register("bob", 70) == "registered"
    assert reg.register("bob", 100) == "registered"  # 10 regular + 20 overtime

    assert reg.set_overtime_rule("carol", 5, 0) == "invalid_request"

    assert reg.calc_salary("alice", 0, 1000) == 9000
    assert reg.calc_salary("bob", 0, 1000) == 10000
    assert reg.calc_salary("carol", 0, 1000) is None

    # open session should not count toward calc_salary()
    assert reg.register("bob", 200) == "registered"  # entry, still open
    assert reg.calc_salary("bob", 0, 1000) == 10000


def test_level_4():
    pass  # TODO: add asserts for your merge design


if __name__ == "__main__":
    # Uncomment each level as you reach it.
    test_level_1()
    test_level_2()
    # test_level_3()
    # test_level_4()

    print("All checks passed.")
