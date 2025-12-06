from load_image import ft_load
import matplotlib.pyplot as plt
import numpy as np


def main():
    """
    a small program to rotate  the image by transposing
    """
    image = ft_load("animal.jpeg")
    print(image)
    zoomedImage = image[100:500, 450:850]
    r = zoomedImage[:,:,0]
    g = zoomedImage[:,:,1]
    b = zoomedImage[:,:,2]
    greyscale = 0.2989 * r + 0.5870 * g + 0.1140 * b
    greyscale = greyscale.astype(int)
    greyscale = greyscale.reshape((greyscale.shape[0], greyscale.shape[1], 1))
    transposedImage = np.zeros((greyscale.shape[0], greyscale.shape[1], greyscale.shape[2]))
    # .T would have done the job fine but unsure if allowed
    # here is my manual way
    for i in range(greyscale.shape[0]):
        for j in range(greyscale.shape[1]):
            for k in range(greyscale.shape[2]):
                transposedImage[j,i,k] = greyscale[i,j,k]
    print(f"New shape after slicing: {transposedImage.shape}")
    print(transposedImage)
    plt.imshow(transposedImage, cmap="gray")
    # plt.imshow(image)
    plt.savefig("output_image.jpeg")

if __name__ == "__main__":
    main()