import cv2 as cv

img=cv.imread('photos/park.jpg')

cv.imshow('Park',img)

#converting to graysacle
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("Gray",gray)

#blur image
blur=cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)
cv.imshow("blur",blur)

# edge cascade
#canny_edge=cv.Canny(img,125,175)
canny_edge=cv.Canny(blur,125,175)
cv.imshow("canny edges",canny_edge)

#Dilating the image
dilate=cv.dilate(canny_edge,(3,3),iterations=5)
cv.imshow('Dilated',dilate)

#eroding
eroded=cv.erode(dilate,(3,3),iterations=1)
cv.imshow('eroded',eroded)

#resize
resized=cv.resize(img,(500,500),interpolation=cv.INTER_AREA)
cv.imshow('resized',resized)

#cropping
cropped=img[50:200,200:400]
cv.imshow("cropped",cropped)


cv.waitKey(0)