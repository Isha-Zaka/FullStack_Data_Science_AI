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





