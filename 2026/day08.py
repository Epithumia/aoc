from math import ceil, sqrt

with open("2026/input/day08") as f:
    raw = f.read().splitlines()

    seed = raw[0].split(": ")[1].strip()
    start = int(raw[1].split(": ")[1].strip())
    length = int(raw[2].split(": ")[1].strip())


def pos_max(i, seed_len):
    return int(0.5 * (i + 1) * i) + seed_len - 1


def iter_from_pos(i, seed_len):
    return ceil(0.5 * (sqrt(8 * (i + 1) - 8 * seed_len + 1) - 1))


def pass_letter(pos, seed):
    if pos < len(seed):
        return seed[pos]
    seed_len = len(seed)
    iter = iter_from_pos(pos, seed_len)
    p_max = pos_max(iter, seed_len)
    offset = p_max - pos
    return pass_letter(iter + offset - 1, seed)


password1 = "".join(pass_letter(i, seed) for i in range(start - 1, start + length - 1))
print(f"Part 1: {password1}")

start = start + 100000000000000
password2 = "".join(pass_letter(i, seed) for i in range(start - 1, start + length - 1))
print(f"Part 2: {password2}")
