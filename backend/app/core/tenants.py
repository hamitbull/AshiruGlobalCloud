def get_plan_limits(plan):
    if plan == "starter":
        return {"vms": 2, "cpu": 2, "ram": 2048}
    if plan == "business":
        return {"vms": 10, "cpu": 8, "ram": 16384}
    return {"vms": 100, "cpu": 64, "ram": 262144}
