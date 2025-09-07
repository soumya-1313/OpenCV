import cv2 as cv

img=cv.imread('photos/cat_large.jpg')
cv.imshow('Cat',img)



#rescaling and resizing
def rescaleFrame(frame,scale=0.75):
    #video,images,live video
    width=int(frame.shape[1] *scale)
    height=int(frame.shape[0] *scale)
    dimensions=(width,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)

resized_image=rescaleFrame(img)
cv.imshow('iamge resized',resized_image)


def changeRes(width,height):
    #live videos
    capture.set(3,width)
    capture.set(4,height)

# reading videos
capture=cv.VideoCapture('Videos/dog.mp4') # videoCapture(0) here 0 refers as capturing videos from webcam,1 as firstcam

while True:
    isTrue,frame=capture.read()#frame=reads frame by frame

    frame_resized=rescaleFrame(frame)
    cv.imshow('Video',frame)
    cv.imshow('Video resized',frame_resized)
    if cv.waitKey(20) & 0xFF==ord('d'):    
        break

capture.release()
cv.destroyAllWindows()
#cv.waitKey(0) #it waits for delay for a keyboard key to be pressed

