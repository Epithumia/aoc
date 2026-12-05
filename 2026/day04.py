with open("2026/input/day04") as f:
    barcodes = f.read().strip().splitlines()


def check_match(pattern, barcode):
    n = len(pattern)
    pattern = list(pattern)
    for i in range(0, len(barcode), n):
        for j in range(n):
            # If i+j is out of bounds, we can stop checking
            if i + j >= len(barcode):
                break
            # Is character j in the pattern a "?" ? If yes, replace it with character j in the barcode section
            if pattern[j] == "?":
                pattern[j] = barcode[i + j]
            elif pattern[j] != barcode[i + j] and barcode[i + j] != "?":
                return False
    return True


score = 0

for barcode in barcodes:
    for i in range(1, len(barcode) + 1):
        if check_match(barcode[0:i], barcode):
            score += i
            break

print("Part 1:", score)

giant_barcode = "".join(barcodes)
for i in range(1, len(giant_barcode) + 1):
    if check_match(giant_barcode[0:i], giant_barcode):
        print("Part 2:", i)
        break
