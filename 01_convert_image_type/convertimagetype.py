import cv2 
import imutils

img = cv2.imread('Orignal.png') #read the image
resized = imutils.resize(img, width=400) #resize the image
cv2.imshow('Orignal.png', img) #show the original image

# cv2.imshow('Resized.jpg', resized) #show the resized image
cv2.imwrite('Resized.jpg', resized) #save the resized image

cv2.waitKey(0) #wait for a key press
cv2.destroyAllWindows() #close all windows