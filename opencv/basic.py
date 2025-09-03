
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
    path = "/Downloads/logo-maker"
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





# shape returns you width and height and channels - 3 elements
# it tells you width and height of the image and also what color of the image is (rgb or grayscale)


img = cv2.imread("/Downloads/logo-maker/bg image.jpg")
img.shape



w,h,c = img.shape
w,h,c

(3610, 5415, 3)

# chanign the colors of the iamges into grayscale and real color(rgb) or alpha


img  = cv2.imread(r"/Downloads/horse.jpg" , 1)   # 1 means original color
re_img = cv2.resize(img, (700,700))
cv2.imshow("original img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()


img.shape
(2334, 3502, 3)



img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , 0)  # converting into gray scale
re_img = cv2.resize(img, (300,300))
cv2.imshow("horse img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()

img.shape
(2334, 3502)


img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , -1)  
re_img = cv2.resize(img, (700,700))
cv2.imshow("alpha img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()




img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , cv2.IMREAD_GRAYSCALE)  # converting into gray scale
re_img = cv2.resize(img, (300,300))
cv2.imshow("horse img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()



img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , cv2.IMREAD_COLOR)  # converting into gray scale
re_img = cv2.resize(img, (300,300))
cv2.imshow("horse img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()


img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , cv2.IMREAD_UNCHANGED)  # converting into gray scale
re_img = cv2.resize(img, (300,300))
cv2.imshow("horse img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()



img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg" , cv2.IMREAD_ANYCOLOR)  # converting into gray scale
re_img = cv2.resize(img, (300,300))
cv2.imshow("horse img" ,re_img)
cv2.waitKey(1000)
cv2.destroyAllWindows()


#########
# Text over Image using cv2
#########


# putText (img, text, origin , fontFace, fontScale, color, thickness, lineType, bottomLeftOrigin(option))

# org = origin => (X coordinate Value, Y Coordinate Value)

# fontFace = Font style => different styles like Simplex, plain, duplex, Italic ==> All are used of Font Hershey 

# fontScale => Size of Text => 

# color => (BGR) In this, we have color in BGR(0,0,0) - any color range in from 0 to 255

# thickness => it is the thickness of the font

# lineType => this controls how the edges of the text (or any shape) are drawn. shapes can look sharper, smoother, or more sketch-like.
 
# bottomLeftOrigin (Optional Parameter) => It tells if you want to start from bottom rather than top




img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg") 
re_img = cv2.resize(img, (700,700))

txt = cv2.putText(img = re_img, text = "This is Horse",
org = (50, 100),
fontFace = cv2.FONT_HERSHEY_DUPLEX,
fontScale = 3,
color = (0,0,255),
thickness = 3,
lineType = cv2.LINE_4,
bottomLeftOrigin = False )

cv2.imshow("alpha img" ,txt)
cv2.waitKey(1000)
cv2.destroyAllWindows()



#with bottom left origin = True


img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg") 
re_img = cv2.resize(img, (700,700))

txt = cv2.putText(img = re_img, text = "This is Horse",
org = (50, 70),
fontFace = cv2.FONT_HERSHEY_DUPLEX,
fontScale = 3,
color = (0,0,255),
thickness = 3,
lineType = cv2.LINE_8,
bottomLeftOrigin = True )

cv2.imshow("alpha img" ,txt)
cv2.waitKey(1000)
cv2.destroyAllWindows()



# showing Mirror Text on the image


img  = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg") 
re_img = cv2.resize(img, (700,700))

txt = cv2.putText(img = re_img, text = "This is Horse",
org = (50, 70),
fontFace = cv2.FONT_HERSHEY_DUPLEX,
fontScale = 3,
color = (0,0,255),
thickness = 3,
lineType = cv2.LINE_8,
bottomLeftOrigin = False )

txt = cv2.putText(img = re_img, text = "This is Horse",
org = (50, 90),
fontFace = cv2.FONT_HERSHEY_DUPLEX,
fontScale = 3,
color = (0,0,255),
thickness = 3,
lineType = cv2.LINE_8,
bottomLeftOrigin = True )

cv2.imshow("alpha img" ,txt)
cv2.waitKey(1000)
cv2.destroyAllWindows()


# showing image using pillow library (previously python image library)


from PIL import Image
import cv2

img = Image.open("/Users/ishaz/Downloads/horse.jpg")


img.size



# Merging two images together


import cv2


img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")
r_img1 = cv2.resize(img1, (700,700))
r_img2 = cv2.resize(img2, (700,700))

cv2.imshow("elephant" ,r_img2)
cv2.waitKey(0)
cv2.destroyAllWindows()



img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")
r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

newimg = cv2.addWeighted(r_img1, 1,r_img2, 1, 1 )

cv2.imshow("elephant" ,newimg)
cv2.waitKey(0)
cv2.destroyAllWindows()




img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")
r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

newimg = cv2.addWeighted(r_img1, 0.5,r_img2, 1, 1 )

cv2.imshow("elephant" ,newimg)
cv2.waitKey(0)
cv2.destroyAllWindows()


#substracting the image



img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")
r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

newimg = cv2.subtract(r_img1,r_img2)

cv2.imshow("elephant" ,newimg)
cv2.waitKey(0)
cv2.destroyAllWindows()



# Bitwise Operation on images - 0 means black and 1 means white



img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")

r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

new = cv2.bitwise_and(r_img1 , r_img2)

h = np.hstack((r_img1 , r_img2 , new))
cv2.imshow("horizontal" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()



img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")

r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

new = cv2.bitwise_or(r_img1 , r_img2)

h = np.hstack((r_img1 , r_img2 , new))
cv2.imshow("horizontal" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()



import os

list = os.listdir(r"/Downloads/python-folder")
list


img1 = cv2.imread(r"/Downloads/python-folder/python-11.png")

r_img1 = cv2.resize(img1, (600,600))

h = cv2.bitwise_not(r_img1)

cv2.imshow("bitwise not" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()



####   Image Pyramid


img = cv2.imread("img3.jpg")
print (img.shape)

new = cv2.pyrDown(img)
print(new.shape)


cv2. imhow( "img name",img)   # the size was very large
cv2. imshow ("img name", new) # it is half of the size of the original image
cv2. waitkey(0)
cv2.destroyAllWindows



img = cv2.imread("img3.jpg")
print (img.shape)

new = cv2.pyrDown(img)   # it will convert the image into half size of original 
print(new.shape)

img_2nd = cv2.pyrDown(new)   # it will convert the image into half size of new image
print(img_2nd.shape)

img_3rd = cv2.pyrDown(img_2nd)   # it will convert the image into half size of img_2nd image
print(img_3rd.shape)


cv2. imhow( "img name", img)   # the size was very large
cv2. imshow ("img name", new)
cv2. imshow ("img name", img_2nd)
cv2. imshow ("img name", img_3rd) # it will be very little size of the original image
cv2. waitkey(0)
cv2.destroyAllWindows







####  Image Translation:

#warpAffine is used to translate the iamge

#cropping or hiding depends on the values in the array
img = cv2. imread("img4.jpg" )
img = cv2. resize (img, (500,500))

print (img. shape)

# if we flip these digits in m, warpAffine will do changes accordingly
m = np. float32([[1,10,100], [10,11,50]1)
new = cv2. warpAffine(img, m, (500,500))



###    Background Substraction:


org_v = cv2.VideoCapture(r"C: \Users\Desktop\opencv\New folder\New folder")
sub_m = cv2. createBackgroundSubtractorMOG2 ()

while True:
   r, frame = org_v.read()
     if r == True:
        frame = cv2.resize(frame, (700,500))
        sub_v = sub_m. apply(frame)
        cv2. imshow("wscube_sub", sub_v)
        cv2. imshow("wscube_org", frame)
      if cv2.waitkey (25) & Oxff == ord("p"):
        break
      else:
         break
org_v.release()
cv2.destroyAllWindows()


#  Arithmetic Operations on Images

 img1 = cv2.imread(r"/Downloads/horse.jpg")
img2 = cv2.imread(r"/Downloads/elephant.jpeg")
r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

newimg = cv2.addWeighted(r_img1, 1,r_img2, 1, 1 )
 # after img1, we are giving its aplha 1, then 2nd image and its aplha, then alpha for the final image

cv2.imshow("elephant" ,newimg)
cv2.waitKey(0)
cv2.destroyAllWindows()



# And Operator


img1 = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg")
img2 = cv2.imread(r"/Users/ishaz/Downloads/elephant.jpeg")

r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))


new = cv2.bitwise_and(r_img1 , r_img2)


h = np.hstack((r_img1 , r_img2 , new))
cv2.imshow("horizontal" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()




# Or operator


img1 = cv2.imread(r"/Users/ishaz/Downloads/horse.jpg")
img2 = cv2.imread(r"/Users/ishaz/Downloads/elephant.jpeg")

r_img1 = cv2.resize(img1, (600,600))
r_img2 = cv2.resize(img2, (600,600))

new = cv2.bitwise_or(r_img1 , r_img2)

h = np.hstack((r_img1 , r_img2 , new))
cv2.imshow("horizontal" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()



# Not Operator

img1 = cv2.imread(r"/Users/ishaz/Downloads/python-folder/python-11.png")

r_img1 = cv2.resize(img1, (600,600))

h = cv2.bitwise_not(r_img1)

cv2.imshow("bitwise not" , h)
cv2.waitKey(0)
cv2.destroyAllWindows()




