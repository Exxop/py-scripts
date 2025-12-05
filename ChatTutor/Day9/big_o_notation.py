import time

# O(1) → Constant
def constant_time(n):
    return n[0]

# O(n) → Linear
def linear_time(n):
    for i in n:
        pass

# O(n^2) → Quadratic
def quadratic_time(n):
    for i in n:
        for j in n:
            pass

# Measure speed
data = list(range(10_000))

for func in [constant_time, linear_time, quadratic_time]:
    start = time.time()
    func(data)
    print(f"{func.__name__}: {time.time() - start:.6f} sec")
