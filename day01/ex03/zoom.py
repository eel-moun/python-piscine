from load_image import ft_load
import matplotlib.pyplot as plt


def main():
    image = ft_load("animal.jpeg")
    print(image)
    zoomedImage = image[100:500, 450:850]
    r = zoomedImage[:,:,0]
    g = zoomedImage[:,:,1]
    b = zoomedImage[:,:,2]
    greyscale = 0.2989 * r + 0.5870 * g + 0.1140 * b
    greyscale = greyscale.astype(int)
    greyscale = greyscale.reshape((greyscale.shape[0], greyscale.shape[1], 1))
    print(f"New shape after slicing: {greyscale.shape}")
    print(greyscale)
    plt.imshow(greyscale, cmap="gray")
    # plt.imshow(image)
    plt.savefig("output_image.jpeg")

if __name__ == "__main__":
    main()