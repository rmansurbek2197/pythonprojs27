from PIL import Image
import numpy as np
import matplotlib.pyplot as plt

def grayscale(image_path):
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    height, width, channels = img_array.shape
    grayscale_image = np.zeros((height, width), dtype=np.uint8)
    for i in range(height):
        for j in range(width):
            grayscale_image[i, j] = int((img_array[i, j, 0] + img_array[i, j, 1] + img_array[i, j, 2]) / 3)
    return grayscale_image

def display_image(image_path):
    img = Image.open(image_path)
    img.show()

def save_image(image, output_path):
    image = Image.fromarray(image)
    image.save(output_path)

def main():
    image_path = 'input.jpg'
    output_path = 'output.jpg'
    grayscale_image = grayscale(image_path)
    save_image(grayscale_image, output_path)
    display_image(output_path)

def compare_images(image1_path, image2_path):
    img1 = Image.open(image1_path)
    img2 = Image.open(image2_path)
    width, height = img1.size
    pixels1 = img1.load()
    pixels2 = img2.load()
    for i in range(width):
        for j in range(height):
            if pixels1[i, j] != pixels2[i, j]:
                return False
    return True

def test_grayscale():
    image_path = 'input.jpg'
    output_path = 'output.jpg'
    expected_path = 'expected.jpg'
    grayscale_image = grayscale(image_path)
    save_image(grayscale_image, output_path)
    return compare_images(output_path, expected_path)

def generate_random_image(width, height):
    img = Image.new('RGB', (width, height))
    pixels = img.load()
    for i in range(width):
        for j in range(height):
            pixels[i, j] = (np.random.randint(0, 256), np.random.randint(0, 256), np.random.randint(0, 256))
    return img

def test_grayscale_random():
    width, height = 100, 100
    img = generate_random_image(width, height)
    img.save('random.jpg')
    grayscale_image = grayscale('random.jpg')
    save_image(grayscale_image, 'random_grayscale.jpg')

if __name__ == '__main__':
    main()
    test_grayscale()
    test_grayscale_random()
    plt.imshow(grayscale('input.jpg'), cmap='gray')
    plt.show()