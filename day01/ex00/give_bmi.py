import numpy as np

def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
    """
    Docstring for give_bmi
    
    :param height: a list of heights
    :type height: list[int | float]
    :param weight: a list of weights
    :type weight: list[int | float]
    :return: a list containing the correct bmi
    :rtype: list[int | float]
    """
    try:
        if(all(isinstance(item, (int, float)) for item in height) and
           all(isinstance(item, (int, float)) for item in weight) and
           len(height) == len(weight)):
            a = np.array(height)
            b = np.array(weight)
            bmi = b / (a**2)
            return bmi.tolist()
        else:
            raise AssertionError("Bad arguments")
            
    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")
        return list()

def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """
    Docstring for apply_limit
    
    :param bmi: bmi
    :type bmi: list[int | float]
    :param limit: the limit
    :type limit: int
    :return: a bool array
    :rtype: list[bool]
    """
    try:
        if(all(isinstance(item, (int, float)) for item in bmi) and
            isinstance(limit, int)):
            a = np.array(bmi)
            res = a >= limit
            return res
        else : 
            raise AssertionError("Bad arguments")         
    except AssertionError as e:
        print(f"{type(e).__name__}: {e}")
        return list()