import cv2, os
haar_file = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
base_dir = os.path.dirname(os.path.abspath(__file__))
datasets = os.path.join(base_dir, "datasets") 
sub_data = 'Ompal singh'  # All the faces data will be present this folder

path = os.path.join(datasets, sub_data)
if not os.path.isdir(path):
    os.makedirs(path, exist_ok=True)
(width, height) = (130, 100)   


face_cascade = cv2.CascadeClassifier(haar_file)

webcam = cv2.VideoCapture(0)

count = 1
while count < 101:
    print(count)
    (_, im) = webcam.read()

    gray = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(gray, 1.3, 4)
    
    for (x,y,w,h) in faces:
        cv2.rectangle(im,(x,y),(x+w,y+h),(255,0,0),2)
        face = gray[y:y + h, x:x + w]
        face_resize = cv2.resize(face, (width, height))
        cv2.imwrite('%s/%s.png' % (path,count), face_resize)
    count += 1
	
    cv2.imshow('OpenCV', im)
    key = cv2.waitKey(10)
    if key == 27 or key == ord('q'):
        break
webcam.release()
cv2.destroyAllWindows()
