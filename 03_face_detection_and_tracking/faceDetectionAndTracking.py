import cv2  # Import the OpenCV library for computer vision tasks

# Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

cam = cv2.VideoCapture(0)  # Initialize the webcam for video capture

while True:
    ret, frame = cam.read()  # Read a frame from the webcam
    if not ret:
        break  # Exit the loop if the frame is not captured successfully

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # Convert the frame to grayscale for face detection
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)  # Detect faces in the frame

    for (x, y, w, h) in faces:  # Loop through detected faces
        cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)  # Draw a rectangle around each detected face

    cv2.imshow('Face Detection', frame)  # Display the frame with detected faces

    if cv2.waitKey(10) & 0xFF == ord('q'):  # Exit the loop when 'q' key is pressed
        break

cam.release()  # Release the webcam
cv2.destroyAllWindows()  # Close all OpenCV windows