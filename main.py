import cv2 as cv                   # opencv-python
from PIL import Image         # pillow
# import pygame                 # pygame
import sys



def main():

    capture = cv.VideoCapture(0)  # open the default camera

    while True:

        ret, frame = capture.read()  # read a frame from the camera

        if not ret:
            print("Can't receive the capture frame. (Stream end)")
            break

        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)  # convert the frame to grayscale
        cv.imshow('frame', gray)  # display the resulting frame

        if cv.waitKey(1) == ord('q'):  # wait for 'q' key to exit
            break
    capture.release()#releases camera meaning stream is stopped
    cv.destroyAllWindows()#closes all the windows opened by opencv

if __name__ == "__main__":
    main()