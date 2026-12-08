from pulp import *

prob = LpProblem("myProblem", LpMinimize)

vars = {}

with open("2026/input/day07") as f:
    raw = f.read().splitlines()

for line in raw:
    if "is at" in line:
        parts = line.split(" is at ")
        if parts[0] not in vars:
            x = prob.add_variable(
                f"x_{parts[0]}", lowBound=int(parts[1].split(",")[0]), upBound=int(parts[1].split(",")[0])
            )
            y = prob.add_variable(
                f"y_{parts[0]}", lowBound=int(parts[1].split(",")[1]), upBound=int(parts[1].split(",")[1])
            )
            vars[parts[0]] = (x, y)
        x, y = vars[parts[0]]
        prob += x == int(parts[1].split(",")[0])
        prob += y == int(parts[1].split(",")[1])
    elif "is between" in line:
        parts = line.split(" is between ")
        if parts[0] not in vars:
            x_a = prob.add_variable(f"x_{parts[0]}")
            y_a = prob.add_variable(f"y_{parts[0]}")
            vars[parts[0]] = (x_a, y_a)
        if parts[1].split(" and ")[0] not in vars:
            x_b = prob.add_variable(f"x_{parts[1].split(' and ')[0]}")
            y_b = prob.add_variable(f"y_{parts[1].split(' and ')[0]}")
            vars[parts[1].split(" and ")[0]] = (x_b, y_b)
        if parts[1].split(" and ")[1] not in vars:
            x_c = prob.add_variable(f"x_{parts[1].split(' and ')[1]}")
            y_c = prob.add_variable(f"y_{parts[1].split(' and ')[1]}")
            vars[parts[1].split(" and ")[1]] = (x_c, y_c)
        x_a, y_a = vars[parts[0]]
        x_b, y_b = vars[parts[1].split(" and ")[0]]
        x_c, y_c = vars[parts[1].split(" and ")[1]]
        prob += x_a == (x_b + x_c) / 2
        prob += y_a == (y_b + y_c) / 2
    elif "from" in line:
        parts = line.split(" is ")
        source = parts[0]
        target = parts[1].split(" from ")[1]
        offset_x, offset_y = tuple(map(int, parts[1].split(" from ")[0].split(",")))
        if source not in vars:
            x_s = prob.add_variable(f"x_{source}")
            y_s = prob.add_variable(f"y_{source}")
            vars[source] = (x_s, y_s)
        if target not in vars:
            x_t = prob.add_variable(f"x_{target}")
            y_t = prob.add_variable(f"y_{target}")
            vars[target] = (x_t, y_t)
        x_t, y_t = vars[target]
        x_s, y_s = vars[source]
        prob += x_s == x_t + offset_x
        prob += y_s == y_t + offset_y
    else:
        print(f"Unrecognized line: {line}")


sol = prob.solve(COIN_CMD(msg=0))

print(f"Part 1: {int(vars['SHOVEL'][0].value())},{int(vars['SHOVEL'][1].value())}")
print(f"Part 2: {int(vars['X'][0].value())},{int(vars['X'][1].value())}")
