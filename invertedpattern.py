n = 5
width = 40

for i in range(n, 0, -1):
    pattern = " ".join(["*"] * i)
    print(pattern.center(width))