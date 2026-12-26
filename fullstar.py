n = 5
width = 40

for i in range(1, n + 1):
    pattern = " ".join(["*"] * i)
    print(pattern.center(width))

for i in range(n - 1, 0, -1):
    pattern = " ".join(["*"] * i)
    print(pattern.center(width))