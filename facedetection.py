import cv2
import numpy as np
import os , sys
from PIL import Image

size = 4
haarfile = 'face_haar.xml'
data_sets = 'charan'

cam = cv2.VideoCapture(0)
facecascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

path = os.path.join(data_sets, 'people')
os.makedirs(path, exist_ok = True)
count = 0

while cam.isOpened():
    ret, frame = cam.read()
    if not ret:
        break
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = facecascade.detectMultiScale(gray, 1.5, 5)
    print(len(faces))
    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0,0,255), 2)
        count += 1
        filename = os.path.join(path, f'face_{count}.png')
        cv2.imwrite(filename, face)

    cv2.imshow('face detecetion', frame)
    if cv2.waitKey(1) == 27:
        break
cam.release()
cv2.destroyAllWindows()