from typing import Any
def my_pourcentile(sortedNum, p):
    """
    Docstring for my_pourcentile
    """
    pos: float = (len(sortedNum) - 1) * p
    lower = int(pos)
    upper = lower + 1
    if pos.is_integer():
        return sortedNum[int(pos)]
    return sortedNum[lower] * (upper - pos) + sortedNum[upper] * (pos - lower)

def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """
    ft_statistics calculates statistics based on args and kargs
    """
    if not args:
        for _ in kwargs.values():
            print("ERROR")
        return

    try:
        data = sorted([float(x) for x in args])
        n = len(data)
    except (ValueError, TypeError):
        for _ in kwargs.values():
            print("ERROR")
        return
    mean_val = sum(data) / n
    var_val = sum((x - mean_val) ** 2 for x in data) / n
    std_val = var_val ** 0.5
    if n % 2 == 1:
        median_val = data[n // 2]
    else:
        median_val = (data[n // 2 - 1] + data[n // 2]) / 2
    q1_val = my_pourcentile(data, 0.25)
    q3_val = my_pourcentile(data, 0.75)
    for key, value in kwargs.items():
        if value == "mean":
            print(f"mean: {mean_val}")
        elif value == "median":
            print(f"median: {median_val}")
        elif value == "quartile":
            print(f"quartile: [{q1_val}, {q3_val}]")
        elif value == "std":
            print(f"std: {std_val}")
        elif value == "var":
            print(f"var: {var_val}")