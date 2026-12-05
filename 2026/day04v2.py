SUB = {
    "?": 63,
    "r": 1,
    "o": 2,
    "y": 4,
    "g": 8,
    "b": 16,
    "v": 32,
}

with open("2026/input/day04") as f:
    raw = f.read().strip().splitlines()
    barcodes = []
    for barcode in raw:
        barcodes.append([SUB[c] for c in barcode])


def check_match(barcode, n):
    for i in range(n):
        check = 63
        for j in range(len(barcode) // n + 1):
            if i + j * n >= len(barcode):
                break
            check = check & barcode[i + j * n]
            if check == 0:
                return False
    return True


score = 0

for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        if check_match(barcode, i):
            score += i
            break

print("Part 1:", score)

giant_barcode = [c for barcode in barcodes for c in barcode]
for i in range(1, len(giant_barcode) + 1):
    if check_match(giant_barcode, i):
        print("Part 2:", i)
        break
