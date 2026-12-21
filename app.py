def report(rows):
    failures = []
    total = cost = 0
    for target, predicted, amount in rows:
        if type(amount) is not int or amount < 0:
            raise ValueError("expected a nonnegative cost")
        if target != predicted:
            failures.append(total)
        total += 1
        cost += amount
    if not total:
        raise ValueError("empty evaluation")
    return {"accuracy": (total-len(failures))/total, "failures": failures,
            "cost_micros": cost, "count": total}
