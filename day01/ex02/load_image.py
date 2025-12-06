import matplotlib.pyplot as plt
import array

def ft_load(path: str) -> array:
    """
    Docstring for ft_load
    
    :param path: Description
    :type path: str
    :return: Description
    :rtype: Any
    """
    try:
        image = plt.imread(path)
        print(f"the shape of image is : {image.shape}")
        return image
    except Exception as e:
        print(f"{type(e).__name__} : {e}")
