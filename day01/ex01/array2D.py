import numpy as np

def slice_me(family: list, start: int, end: int) -> list:
    """
    Docstring for slice_me
    
    :param family: the family
    :type family: list
    :param start: the start
    :type start: int
    :param end: the end
    :type end: int
    :return: a list
    :rtype: list
    """
    try:
        if(isinstance(family, list) and
        isinstance(start, int) and
        isinstance(end, int)):
            newFam = np.array(family)
            print(f"my shape is: {newFam.shape}")
            result = newFam[start: end].copy()
            print(f"my new shape is : {result.shape}")
            return result
        else : 
            raise AssertionError("Bad arguments")
    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")
        return list()
    except ValueError as e:
        print(f"{type(e).__name__}: {e}")
        return list()