def f(x: float) -> float:
    return x ** 2


def numeric_derivative(func, x: float, h: float) -> float:
    return (func(x + h) - func(x)) / h


for h in [0.1, 0.01, 0.001]:
    print(h, numeric_derivative(f, 3, h))