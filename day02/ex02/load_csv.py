import pandas as pd

def load(path: str) -> pd.DataFrame | None:
    """
    this function loads csv data from a file given a path
    
    :param path: the path
    :type path: str
    :return: dataframe or None
    :rtype: DataFrame | None  in case of error
    """
    try:
        data = pd.read_csv(path)
        print(f"Loading dataset of dimensions: {data.shape}")
        return data
    except Exception as e: 
        print(f"{type(e).__name__} : {e}")
        return None