
import numpy as np

np.arange(3,15).reshape(3,4)


b = np.arange(3,27).reshape(6,4)

array([[ 3,  4,  5,  6],
       [ 7,  8,  9, 10],
       [11, 12, 13, 14],
       [15, 16, 17, 18],
       [19, 20, 21, 22],
       [23, 24, 25, 26]])



type(b)
numpy.ndarray


print(b[1,2])
9


print(b[2,-1])
14

c = np.arange(3,27)
array([ 3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
       20, 21, 22, 23, 24, 25, 26])


c[1,2]
# Error becuase its one dimentional array


arr = np.arange(1,13)
array([ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12])



print(arr.max())
12


print(arr.min())
1


print(arr.sum())
78

print(arr.mean())
6.5


b = array([[ 3,  4,  5,  6],
       [ 7,  8,  9, 10],
       [11, 12, 13, 14],
       [15, 16, 17, 18],
       [19, 20, 21, 22],
       [23, 24, 25, 26]])



b[:,2]

array([ 5,  9, 13, 17, 21, 25])

id(b)
5839782128


b<10
array([[ True,  True,  True,  True],
       [ True,  True,  True, False],
       [False, False, False, False],
       [False, False, False, False],
       [False, False, False, False],
       [False, False, False, False]])



mat[mat<10]
array([3, 4, 5, 6, 7, 8, 9])




mat[mat==10]
array([10])



mat[mat!=10]
array([ 3,  4,  5,  6,  7,  8,  9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
       21, 22, 23, 24, 25, 26])




mat[mat<=10]
array([ 3,  4,  5,  6,  7,  8,  9, 10])




# Pillow library Image is used to open, edit images
from PIL import Image

horse_img = Image.open(r'/Users/ishaz/Downloads/horse.jpg')
horse_img



leaf_img = Image.open(r'/Users/ishaz/Downloads/leaf.jpeg')
leaf_img



