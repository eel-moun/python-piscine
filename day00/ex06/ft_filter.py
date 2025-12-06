
def ft_filter(func, arg) -> list:
    """
    filter(function or None, iterable) --> filter object

    Return an iterator yielding those items of iterable for which function(item)
    is true. If function is None, return the items that are true.
    """
    res = []
    if func is None:
        res = [element for element in arg if element]
    else :
        res = [element for element in arg if func(element)]
    return res
