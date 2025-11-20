import cv2
import numpy as np # for mathematical python
import time
count = 0
bg = 0
raw_video = cv2.VideoCapture("InvisibleManProject\InvisibleMan.mp4")#loading the video
# capture the background so that collour is removed from the shoot
for i in range (60):
    return_value,bg = raw_video.read()
    if not return_value:
        continue # if the video is not readable then the return will be nothing
bg = np.flip(bg,axis = 1) # flip the background so it is mirrored
# frames are photos put together to make a video
#process the video frame bt frame
while raw_video.isOpened():# for the time the video is opened
    return_value,image = raw_video.read()
    if not return_value:
        break
    count += 1
    image = np.flip(image,axis = 1)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower_red1 = np.array([0, 100, 50])
    upper_red1 = np.array([10, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    # defining hsv range for red colour
    lower_red2 = np.array([160, 100, 50])
    upper_red2 = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask = mask1 + mask2 #combining both masks