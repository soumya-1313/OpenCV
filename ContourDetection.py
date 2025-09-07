import cv2 as cv
import numpy as np


img=cv.imread('photos/cats.jpg')

cv.imshow('Cats',img)

blank=np.zeros(img.shape,dtype='uint8')
cv.imshow('Blank',blank)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("grav",gray)

blur=cv.GaussianBlur(gray,(5,5),cv.BORDER_DEFAULT)
cv.imshow("blurred",blur) 

canny=cv.Canny(blur,125,175)
cv.imshow("canny edges",canny)
contours,hierarchies=cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)#retr_list=list of all the contours,retr_external=only the external contours,tree=heirrachical contours,contour approximation method->chain_approx_none=all contours,simple=compresses into most sense

# ret,thresh=cv.threshold(gray,125,255,cv.THRESH_BINARY)#<125=black(0) >125=white(255)
# cv.imshow("thresh image",thresh)

#contours,hierarchies=cv.findContours(thresh,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
print(f'{len(contours)} contours found!')

#draw contours on blank image
cv.drawContours(blank,contours,-1,(0,0,255),1)
cv.imshow('contours drawn',blank)
cv.waitKey(0)