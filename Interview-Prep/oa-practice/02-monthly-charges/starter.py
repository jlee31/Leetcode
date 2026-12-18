"""Monthly Charges — fill in calculate_monthly_charges.  Run: python3 starter.py

Don't peek at solution.py until the asserts below pass.
"""


def calculate_monthly_charges(subscriptions, changes, products, usages):
    # TODO
    subs = {}
    active_subs = {} #( user, cost, startday)

    for sub in subscriptions:
        u, s, amount = sub.split(",")
        active_subs[u] = subs.get(u, 0) + int(amount)

    for change in sorted(changes, key=lambda c:c.split(",")[4]):
        u, s, cost, length = change.split(",")
        day = int(day)

    ret = []
    for u,amount in sorted(subs.items()):
        ret.append([u, str(amount)])
    return ret


# ---------- tests (examples from prompt.md, plus a few edge cases) ----------

def test_part_1():
    subs = [
        "user_1,sub_a,1000",
        "user_1,sub_b,2500",
        "user_2,sub_c,500",
        "user_2,sub_d,3000",
        "user_2,sub_e,1500",
        "user_3,sub_f,2000",
    ]
    assert calculate_monthly_charges(subs, [], [], []) == [
        ["user_1", "3500"],
        ["user_2", "5000"],
        ["user_3", "2000"],
    ]


def test_part_2():
    subs = [
        "user_1,sub_a,1000",
        "user_1,sub_b,2500",
        "user_2,sub_c,500",
        "user_3,sub_d,2000",
    ]
    changes = [
        "user_1,sub_a,sub_a_plus,1500,11",
        "user_1,sub_a_plus,sub_a_pro,3000,21",
        "user_2,sub_c,sub_c_premium,1200,16",
    ]
    expected = [["user_1", "4333"], ["user_2", "850"], ["user_3", "2000"]]
    assert calculate_monthly_charges(subs, changes, [], []) == expected

    # same changes, out of order
    assert calculate_monthly_charges(subs, changes[::-1], [], []) == expected

    # floor once at the end, not per subscription: 3 x 333.33 = 1000, not 999
    subs = ["u,s1,1000"]
    changes = ["u,s1,s2,1000,11", "u,s2,s3,1000,21"]
    assert calculate_monthly_charges(subs, changes, [], []) == [["u", "1000"]]


def test_part_3():
    subs = ["user_1,sub_a,1000", "user_2,sub_b,2000"]
    changes = ["user_1,sub_a,sub_a_plus,1500,16"]
    products = ["api_calls,2", "storage_gb,50"]
    usages = [
        "user_1,api_calls,5000",
        "user_1,api_calls,3000",
        "user_1,storage_gb,12",
        "user_2,api_calls,2000",
        "user_2,storage_gb,8",
    ]
    assert calculate_monthly_charges(subs, changes, products, usages) == [
        ["user_1", "17850"],
        ["user_2", "6400"],
    ]

    # usage-only user still appears
    assert calculate_monthly_charges([], [], ["api_calls,2"], ["u9,api_calls,10"]) == [
        ["u9", "20"]
    ]


def test_part_4():
    subs = ["user_1,sub_a,2000", "user_2,sub_b,1000"]
    products = [
        "api_calls,1000,5",
        "api_calls,5000,3",
        "api_calls,inf,1",
        "storage_gb,10,100",
        "storage_gb,inf,75",
    ]
    usages = [
        "user_1,api_calls,7000",
        "user_1,storage_gb,25",
        "user_2,api_calls,800",
    ]
    assert calculate_monthly_charges(subs, [], products, usages) == [
        ["user_1", "23125"],
        ["user_2", "5000"],
    ]

    # usage summed per product BEFORE tiering: 600 + 600 = 1200 units
    # -> 1000*5 + 200*3 = 5600 (not 600*5 + 600*5 = 6000)
    usages = ["u,api_calls,600", "u,api_calls,600"]
    assert calculate_monthly_charges([], [], products, usages) == [["u", "5600"]]

    # exactly on a tier boundary
    assert calculate_monthly_charges([], [], products, ["u,api_calls,1000"]) == [
        ["u", "5000"]
    ]


if __name__ == "__main__":
    # Uncomment each part as you reach it.
    test_part_1()
    # test_part_2()
    # test_part_3()
    # test_part_4()

    print("All checks passed.")
