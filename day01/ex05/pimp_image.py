import array
import numpy as np
import matplotlib.pyplot as plt

def ft_invert(array) -> array:
    img_arr = 255 - array
    plt.imshow(img_arr)
    plt.savefig("inverted.jpeg")
    return img_arr
    
def ft_red(array) -> array:
    img_arr = array.copy()
    img_arr[:, :, 1] = 0
    img_arr[:, :, 2] = 0
    plt.imshow(img_arr)
    plt.savefig("red.jpeg")
    return img_arr

def ft_green(array) -> array:
    img_arr = array.copy()
    img_arr[:, :, 0] = 0
    img_arr[:, :, 2] = 0
    plt.imshow(img_arr)
    plt.savefig("green.jpeg")
    return img_arr

def ft_blue(array) -> array:
    img_arr = array.copy()
    img_arr[:, :, 1] =  0
    img_arr[:, :, 0] =  0
    plt.imshow(img_arr)
    plt.savefig("blue.jpeg")
    return img_arr

def ft_grey(array) -> array:
    img_arr = np.mean(array, axis=2)
    img_arr = np.repeat(img_arr[:,:,np.newaxis], 3, axis=2).astype(np.uint8)
    plt.imshow(img_arr)
    plt.savefig("grey.jpeg")
    return img_arr