import timeit
from functools import reduce

lin = lambda x: x / 2 + 2
nums = list(range(0, 10001))
res = list(map(lin, nums))


def func1():
    return reduce(lambda a, b: a + b, res, 0.0)


def func2():
    total = 0.0
    for i in res:
        total += i
    return total


t_func1 = timeit.timeit(func1, number=20)
t_func2 = timeit.timeit(func2, number=20)

print(f"func1: {t_func1}")
print(f"func2: {t_func2}")

one_line=reduce(lambda a, b: a + b / 2 + 2, nums, 0.0)
