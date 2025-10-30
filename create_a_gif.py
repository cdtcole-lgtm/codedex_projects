import imageio.v3 as imageio


filenames = ['lola1.jpg', 'lola2.jpg', 'lola3.jpg']
images = []

for filename in filenames:
    images.apend(iio.imread(filename))

iio.imwrite('lola.gif', images, duration = 500, loop = 0)
