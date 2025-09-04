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
