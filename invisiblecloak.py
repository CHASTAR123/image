import cv2
import numpy as np
import os , sys, time

cap = cv2.VideoCapture(0)
time.sleep(1)
bg = 0
 
for i in range(60):
    ret, bg = cap.read()
    # print(ret)
    if not ret:
        break

bg = np.flip(bg, axis = 1)
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    frame = np.flip(frame, axis = 1)
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lowerred = np.array([100, 40, 40])
    upperred = np.array([100, 255, 255])
#green
    lowergreen = np.array([35, 40, 40])
    uppergreen = np.array([85, 255, 255])

    mask1 = cv2.inRange(hsv, lowergreen, uppergreen)

    mask1 = cv2.morphologyEx(mask1, cv2.MORPH_OPEN, np.ones((3,3),  np.uint8), iterations = 2)
    mask1 = cv2.dilate(mask1, np.ones((3,3),  np.uint8), iterations = 1)
    mask2 = cv2.bitwise_not(mask1)
    res1 = cv2.bitwise_and(bg, bg, mask = mask1)
    res2 = cv2.bitwise_and(frame, frame, mask = mask2)
    finaloutput = cv2.addWeighted(res1, 1, res2, 1, 0)
    cv2.imshow('The invisibility cloak', finaloutput)
    k = cv2.waitKey(10)
    if k == 27:
        break