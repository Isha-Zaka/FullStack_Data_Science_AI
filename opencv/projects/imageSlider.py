
import cv2
import os

list_dir = os.listdir(r"/Downloads/logo-maker") 

for name in list_dir:
    path = "/Downloads/logo-maker"
    img_name = path + "/" + name 
    img = cv2.imread(img_name)
    imgs = cv2.resize(img , (300,300))
    cv2.imshow("project imgs" , imgs)
    cv2.waitKey(5000)
cv2.destroyAllWindows()
