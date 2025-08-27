
img  = cv2.imread(r"/Downloads/horse.jpg")
cv2.imshow("horse img" ,img)
cv2.waitKey(1000)   
# if 1000 is passed then it will close the window after 1000ms, but if 0 is passed then window is only closed when any key is pressed.
cv2.destroyAllWindows()



import cv2

img  = cv2.imread(r"/Downloads/horse.jpg")
re_img = cv2.resize(img, (300,300))  # you have to define the width and height to resize
cv2.imshow("horse img" ,re_img)
cv2.waitKey(0)
cv2.destroyAllWindows()


img  = cv2.imread(r"/Downloads/horse.jpg")

print(img)  # it will print array for that image



import numpy as np

img  = cv2.imread(r"/Downloads/horse.jpg")
re_img = cv2.resize(img, (300,300)) # here we resized the images 
h = np.hstack((re_img , re_img))   # hstack is used to concatenate the images/arrays horizontally
cv2.imshow("horse img" ,h)       #we showed that concatenated images here
cv2.waitKey(0)
cv2.destroyAllWindows()




img = cv2.imread(r"/Downloads/horse.jpg")
re_img = cv2.resize(img , (200,200)) # width x Height
h = np.hstack((re_img, re_img))   # first attach the image horizontally
v = np.vstack((h , h))            # then attach that horizontally created images vertically
cv2.imshow("new image" , v)
cv2.waitKey(0)
cv2.destroyAllWindows()   # to close all the windows but destroyWindow(img) to close only one



import os

list_dir = os.listdir(r"/Downloads/logo-maker")  # if you are trying to get the images from the desktop, then may be it is not allowed
list_dir


for name in list_dir:
    print(name)


for name in list_dir:
    path = "/Downloads/logo-maker"
    imgs = path + "/" + name 
    print(imgs)


for name in list_dir:
    path = "/Downloads/logo-maker"
    img_name = path + "/" + name 
    img = cv2.imread(img_name)
    imgs = cv2.resize(img , (300,300))
    cv2.imshow("project imgs" , imgs)
    cv2.waitKey(5000)
cv2.destroyAllWindows()




import os

list_dir = os.listdir(r"/Downloads/logo-maker") 

for name in list_dir:
    path = "/Downloads/logo-maker"
    img_name = path + "/" + name 
    img = cv2.imread(img_name)
    imgs = cv2.resize(img , (300,300))
    cv2.imshow("project imgs" , imgs)
    cv2.waitKey(0)
cv2.destroyAllWindows()



import os
mylist = os.listdir(r"/Downloads/logo-maker") 

for name in mylist:
    print(name)



import os
mylist = os.listdir(r"Downloads/logo-maker") 

for name in mylist:
    path = "/Users/ishaz/Downloads/logo-maker"
    imgs = path + "/" + name
    print(imgs)



import os
mylist = os.listdir(r"/Downloads/logo-maker") 

for name in mylist:
    path = "/Downloads/logo-maker"
    imgs = path + "/" + name
    img = cv2.imread(imgs)
    re_img = cv2.resize(img , (400 ,400))
    cv2.imshow("new images" , re_img)
    cv2.waitKey(2000)
cv2.destroyAllWindows()
