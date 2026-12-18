"""Monthly Charges — reference solution. Read the *why*, not just the what.

Key ideas:
  1. Keep everything as integers scaled by 30 (the cycle length). A prorated
     charge cost * days / 30 becomes cost * days, and usage u becomes u * 30.
     Then one integer floor-division by 30 at the end is the "floor once"
     rule, with no float error. (Fraction would also work.)
  2. Sort changes by change_day so chains (a -> a_plus -> a_pro) work even
     when changes arrive out of order. Each active sub remembers its
     start_day, so retiring it is just change_day - start_day.
  3. Tiered pricing: sum each user's usage per product first, then walk the
     tiers, taking min(units, upper) - prev_upper units at each price.
"""

from collections import defaultdict

CYCLE = 30


def parse_products(products):
    """product_id -> [(upper_bound, cost_per_unit), ...] in tier order.

    Handles both formats:
      Part 3: "product_id,cost"        -> one tier with upper bound inf
      Part 4: "product_id,upper,cost"
    """
    tiers = defaultdict(list)
    for line in products:
        parts = line.split(",")
        if len(parts) == 2:
            pid, cost = parts
            upper = float("inf")
        else:
            pid, upper, cost = parts
            upper = float("inf") if upper == "inf" else int(upper)
        tiers[pid].append((upper, int(cost)))
    return tiers


def tiered_cost(units, tiers):
    total = 0
    prev = 0
    for upper, cost in tiers:
        if units <= prev:
            break
        in_tier = min(units, upper) - prev
        total += in_tier * cost
        prev = upper
    return total


def calculate_monthly_charges(subscriptions, changes, products, usages):
    # all amounts here are in "cents * 30"
    scaled = defaultdict(int)

    # ---- subscriptions + changes (Parts 1-2) ----
    active = {}  # sub_id -> (user_id, monthly_cost, start_day)
    for line in subscriptions:
        user, sub, cost = line.split(",")
        active[sub] = (user, int(cost), 1)
        scaled[user] += 0  # make sure the user shows up even at 0

    parsed = []
    for line in changes:
        user, old, new, cost, day = line.split(",")
        parsed.append((int(day), user, old, new, int(cost)))
    parsed.sort()  # by change_day

    for day, user, old, new, cost in parsed:
        if old in active:
            o_user, o_cost, o_start = active.pop(old)
            scaled[o_user] += o_cost * (day - o_start)
        active[new] = (user, cost, day)

    for user, cost, start in active.values():
        scaled[user] += cost * (CYCLE + 1 - start)

    # ---- usage (Parts 3-4) ----
    tiers = parse_products(products)
    units = defaultdict(int)  # (user, product) -> total units
    for line in usages:
        user, pid, amount = line.split(",")
        units[(user, pid)] += int(amount)

    for (user, pid), n in units.items():
        scaled[user] += tiered_cost(n, tiers[pid]) * CYCLE

    # ---- floor once, at the end ----
    return [[user, str(scaled[user] // CYCLE)] for user in sorted(scaled)]


if __name__ == "__main__":
    import starter

    starter.calculate_monthly_charges = calculate_monthly_charges
    starter.test_part_1()
    starter.test_part_2()
    starter.test_part_3()
    starter.test_part_4()
    print("All checks passed.")
