import cv2 as cv
import numpy as np
img=cv.imread('photos/park.jpg')
cv.imshow('park',img)

#translations
def translate(img,x,y):
    transMat=np.float32([[1,0,x],[0,1,y]])
    dimen=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimen)

#-x->left
#-y->up
# x->right
# y->down

translated=translate(img,-100,100)
cv.imshow('translated',translated)

#rotation
def rotate(img,angle,rotPoint=None):
    (height,width)=img.shape[:2]

    if rotPoint is None:
        rotPoint=(width//2,height//2)
    
    rotMat=cv.getRotationMatrix2D(rotPoint,angle,1.0)
    dimen=(width,height)

    return cv.warpAffine(img,rotMat,dimen)

rotated=rotate(img,-45)
cv.imshow('rotated',rotated)

# rotated_rotate=rotate(rotated,-45)
# cv.imshow('roatated_rotate',rotated_rotate)

rotated_rotate=rotate(img,-90)
cv.imshow('roatated_rotate',rotated_rotate)

# Resizing
resized=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow("resized",resized)

#flipping
flip=cv.flip(img,0)#0=flip vertically  1=flip horizontally -1=both
cv.imshow("vertical flip",flip)

#cropping
cropped=img[200:400,400:600]
cv.imshow('cropped',cropped)




cv.waitKey(0)