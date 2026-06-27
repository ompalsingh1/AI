import cv2      #openCV library
import time     #delay the process
import imutils  #resize the image

cam=cv2.VideoCapture(0)  #capture the video from webcam
time.sleep(2)  #wait for 2 seconds

firstFrame=None  #initialize the first frame as None
area =500  #set the area threshold for detecting motion

while True:
    _,img=cam.read()  #read the video frame by frame
    img=imutils.resize(img,width=500)  #resize the image
    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)  #convert the image to grayscale
    gray=cv2.GaussianBlur(gray,(21,21),0)  #apply Gaussian blur

    if firstFrame is None:
        firstFrame=gray
        continue

    frameDelta=cv2.absdiff(firstFrame,gray)  #compute the absolute difference between the current frame and the first frame
    thresh=cv2.threshold(frameDelta,25,255,cv2.THRESH_BINARY)[1]  #apply thresholding
    thresh=cv2.dilate(thresh,None,iterations=2)  #dilate the thresholded image
    cnts=cv2.findContours(thresh.copy(),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)[0]  #find contours

    for c in cnts:
        if cv2.contourArea(c)<area:  #if the area of the contour is less than the threshold, skip it
            continue

        (x,y,w,h)=cv2.boundingRect(c)  #get the bounding rectangle of the contour
        cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),2)  #draw a rectangle around the contour

    cv2.imshow("Motion Detector",img)  #display the image
    key=cv2.waitKey(1) & 0xFF  #wait for a key press

    if key==ord("q"):  #if 'q' is pressed, break from the loop
        break

cam.release()  #release the camera
cv2.destroyAllWindows()  #close all windows