class Fancy:
    def __init__(self, raw):
        self.raw = raw
        self.reset()

    def reset(self):
        self.value = 0
        self.buttons = []
        for b in raw:
            if b == "oct":
                self.buttons.append(self.oct)
            elif b == "bksp":
                self.buttons.append(self.bksp)
            elif "->" in b:  # sub
                a, b = b.split("->")
                self.buttons.append(lambda a=a, b=b: self.sub(a, b))
            elif b.startswith("/"):
                a = int(b[1:])
                self.buttons.append(lambda a=a: self.divide(a))
            elif b.startswith("*"):
                a = int(b[1:])
                self.buttons.append(lambda a=a: self.mult(a))
            else:
                a = int(b)
                self.buttons.append(lambda a=a: self.append(a))

    def oct(self):
        self.value = int(oct(self.value)[2:])

    def bksp(self):
        self.value = self.value // 10

    def sub(self, a, b):
        s = str(self.value).replace(str(a), str(b))
        self.value = int(s)

    def divide(self, a):
        self.value = self.value // a

    def mult(self, a):
        self.value = self.value * a

    def append(self, a):
        self.value = int(str(self.value) + str(a))

    def press(self, button):
        self.buttons[button]()

    def part1(self):
        from itertools import product

        score_set = set()
        for perm in product(range(len(self.buttons)), range(len(self.buttons)), range(len(self.buttons))):
            self.value = 0
            for b in perm:
                # print(f"Pressing button {b} with value {self.value}")
                self.press(b)
            score_set.add(self.value)
            # print(f"Permutation {perm} resulted in value {self.value}")

        print(f"Part 1: {sum(score_set)}")

    def part2(self):
        from collections import deque

        q = deque()
        for b in range(len(self.buttons)):
            q.append((0, b))  # (value, button_index)
        values = set()
        while q:
            value, button_index = q.popleft()
            self.value = value
            self.press(button_index)

            if len(str(self.value)) <= 4 and self.value not in values:
                values.add(self.value)
                for b in range(len(self.buttons)):
                    q.append((self.value, b))

        print(f"Part 2: {sum(values)}")

    def __str__(self):
        return f"Value: {self.value}, Buttons: {[b for b in self.buttons]}"


with open("2026/input/day05") as f:
    raw = f.read().strip().splitlines()[0].replace("[", "").replace("]", "").split(" ")

    microwave = Fancy(raw)

    microwave.part1()
    microwave.reset()
    microwave.part2()
