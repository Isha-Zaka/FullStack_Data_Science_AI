#bluring images


org_img = cv2.imread("img6. jpg")
res_img = cv2.resize(org_img, (500,500))

g = cv2.GuassianBlur(res_img, (5,5), 0) # 5,5 is used for blur, more value will blur more
m = cv2.medianBlur(res_img, 5) 
b = cv2.bilateralFilter(res_img, 9, 75, 75) 

h = np.hstack((res_img , g ,m ,b ))
cv2.imshow("two images" , h)
cv2.waitKey(0)
cv2.destroyAllWindows


#rotating images


org_img = cv2.imread("img6. jpg")
res_img = cv2.resize(org_img, (500,500))

w,h = res_img.shape[0] , res_img.shape[1]


m = cv2.getRotationMatrix2D((w/2,h/2), 40, 1)
new_img = cv2.warpAffine(res_img,m, (h,w))

h = np.hstack((res_img , new_img ))
cv2.imshow("two images" , h)
cv2.waitKey(0)
cv2.destroyAllWindows



org_img = cv2.imread("img6. jpg")
res_img = cv2.resize(org_img, (500,500))



h = np.hstack((res_img ,res_img ))
cv2.imwrite("two-images.png" , h)    # it will save the iamge in the folder


cv2.waitKey(0)
cv2.destroyAllWindows



# adding borders on images

org_img = cv2.imread("img6. jpg")
img = cv2.resize(org_img, (500,500))

img1 = cv2.copyMakeBorder(img, 20,20,20,20, cv2.BORDER_CONSTANT, None, value =2)

cv2.imshow("border image" , img1)
cv2.waitKey(0)
cv2.destroyAllWindows



# to reflect the borders of images
img1 = cv2.copyMakeBorder(img, 20,20,20,20, cv2.BORDER_REFLECT)





# playing a video


 cap  =  cv2.VideoCapture("video from folder path")
 
 while cap.isOpened():
      r, frame  = cap.read()  # it returns two things - boolean, and frame
      if r == True:
            cv2.imshow("my video" , frame)
            if cv2.waitKey(25) & 0xff == ord("p").  # passing 25 in waitkey tells about frames per second
                break;
       else:
            break;
            
 cap.release()
 cv2.destroyAllWindows() 



# slow motion


 cap  =  cv2.VideoCapture("video file")
 
 while cap.isOpened():
      rat, frame  = cap.read()  # it returns two things - boolean, and frame
      frame = cv2.resize(frame, (500,500))
      if rat == True:
            cv2.imshow("my video" , frame)
            if cv2.waitKey(5) & 0xff == ord("p").  # passing 5 means now its passing  all the frames in 5 seconds to complete 
                break;
       else:   # if frame is not coming, then we need to break the loop
            break;
            
 cap.release()
 cv2.destroyAllWindows() 



# fast motion


cap  =  cv2.VideoCapture("video file")
 
 while cap.isOpened():
      rat, frame  = cap.read()  # it returns two things - boolean, and frame
      frame = cv2.resize(frame, (500,500))
      if rat == True:
            cv2.imshow("my video" , frame)
            if cv2.waitKey(45) & 0xff == ord("p").  # passing 45 means it will increase the time of passign the frames
                break;
       else:   # if frame is not coming, then we need to break the loop
            break;
            
 cap.release()
 cv2.destroyAllWindows() 




# Morphological Operations:


org_img = cv2.imread("img6. jpg")
img = cv2.resize(org_img, (500,500))


k = np.ones((15,15),пр.int8 )   # if you use(5,5) - it will remove half of the white chann

op = cv2.morphologyEx(img, cv2.MORPH_OPEN, k, iterations = 1)

cv2. imshow("ws" ,img)
cv2. imshow ("ws1", op)
cv2.waitkey(0)
cv2.destroyAllWindows ()





# same for closing using MORPH_CLOSE
org_img = cv2.imread("img6. jpg")
img = cv2.resize(org_img, (500,500))


k = np.ones ((12,12),пр.int8 )
c1 = cv2.morphologyE(img, cv2.MORPH_CLOSE,k,iterations = 1)

cv2. imshow("ws" ,img)
cv2. imshow ("ws1", c1)





k = np.ones ((12,12),пр.int8 )
c1 = cv2.morphologyE(img, cv2.MORPH_GRADIENT,k,iterations = 1)



k = np.ones ((32,32),пр.int8 )
c1 = cv2.morphologyE(img, cv2.MORPH_TOPHAT,k,iterations = 1)



k = np.ones ((32,32),пр.int8 )
c1 = cv2.morphologyE(img, cv2.MORPH_BLACKHAT,k,iterations = 1)





org_img = cv2.imread("img6. jpg")
img = cv2.resize(org_img, (500,500))


m = np.ones ((15,15),np. int8 )

 er = cv2. erode(img, m, iterations = 1)
di = cv2.dilate(img,m, iterations = 1)

cv2.imshow("ws", img)
cv2. imshow("ws1", er)
cv2. imshow ("ws2", di)
cv2.waitKey(0)
cv2.destroyAllWindows() 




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


cv2.imshow( "img name", img)   # the size was very large
cv2.imshow ("img name", new)
cv2.imshow ("img name", img_2nd)
cv2.imshow ("img name", img_3rd) # it will be very little size of the original image
cv2.waitkey(0)
cv2.destroyAllWindows





# warpAffine is used to translate the iamge

# cropping or hiding depends on the values in the array
img = cv2. imread("img4.jpg" )
img = cv2. resize (img, (500,500))

print (img. shape)

// if we flip these digits in m, warpAffine will do changes accordingly
m = np. float32([[1,10,100], [10,11,50]1)
new = cv2. warpAffine(img, m, (500,500))



# Background Substraction

org_v = cv2.VideoCapture(r"C: \Users\WSCUBETECH\OneDrive\Desktop\opencv\New folder\New folder")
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



# Extract images from video:

cap = cv2.VideoCapturer"C: \Users\WSCUBETECH\OneDrive\Desktop\opencv\New folder\New folder\Advanced.mp4")
c = 0
while True :
r,frame = cap. read)
if r ==True :
    filename = "C://Users//WSCUBETECH//OneDrive//Desktop//opencv//New folder//New folder//New folder//org_img_"+str(c)+".png'
    cv2. imwrite(filename,frame)
    cv2. imshow ("wscube", frame)
    C=C+1
    if cv2.waitkey(25) & Oxff == ord("p"):
        break
else:
  break
cap. release )
cv2. destroyAllWindows ()



#cvtColor

rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)



# Crop images

# Crop: from y=50 to y=200 and x=100 to x=300   - to get the specific area of the image

cropped_img = img[:200, ]   # from y,  i am saying from start to 200



img[: , 200:]      # from x, from 200 to end


#Creating white blank image:

new_img = np.ones((500,500,3), np.uint8)*255
cv2.imshow("wscube",new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()



# Creating black blank image:

new_img = np.zeros((500,500,3), np.uint8)*255
cv2.imshow("wscube",new_img)
cv2.waitKey(0)
cv2.destroyAllWindows()




img = np.zeros ((500,500,3),np.uint8)*255     # here first creating a blank image

cv2.namedWindow("colour").        # this will be window name


# onchange function actually the changes but here we dont need it so 
# we can craete a function wscube to pass here which do nothings.



#   Color Picker project


def wscube(x):
  pass
  

cv2.createTrackbar("R", "colour", 0,255, wscube)    # these will create trackers 
cV2.createTrackbar("G"', "colour", 0,255, wscube)  # 0 to 255 is a range
cv2.createTrackbar("B" , "colour",0,255,wscube)

while True:
   cv2. imshow("colour" , img)
   if cv2. waitkey(1) & Oxff == ord("p"):
   break 
   r = cv2.getTrackbarPos("R", "colour")      # getting the data on that trackbars
   g = CV2.getTrackbarPos("G" , "colour")
   b = cv2.getTrackbarPos("B", "colour")
   img[:] = [b,g, r]
   
cv2.destroyAllWindows() 






# methods to rotate

#Flip Image:
img = cv2.fLip (img,1)# y axis
img = cv2.fLip(img,0) # x axis

img = cv2.flip(img,-1) # x,yaxis



# rotate
img = cv2.rotate(img, cv2. ROTATE_90_COUNTERCLOCKWISE)

# you can rotate in 90 or 180 degree - different methods are available



# Transpose
img = cv2.transpose(img)



# Making Video using device camera/webcam:
cap = cv2.VideoCapture(0)
while cap.isOpened():
    r,frame = cap.read()
    if r == True:
        cv2. imshow("wscube", frame)
        if cv2.waitkey(25) & Oxff == ord("p"):
            break
    else:
         break
         
cap.release()
cv2.destroyAllWindows()

