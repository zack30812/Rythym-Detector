import cv2 as cv
import Rythym
import sys
import numpy as np
import math

def is_music(gFrame):
    # This function will eventually contain the code to determine if music is being played.
    isMusic = False
    
    #test version
    gFrame = cv.imread('test.png', cv.IMREAD_GRAYSCALE)

    if gFrame is None:
        return isMusic

    edges = cv.Canny(gFrame, 50, 150, None, 3) 
    lines = cv.HoughLinesP(edges, 1, np.pi / 180, 100, minLineLength=50, maxLineGap=10)

    cdst = cv.cvtColor(edges, cv.COLOR_GRAY2BGR)
    cdstP = np.copy(cdst)

    if lines is not None:
        for i in range(0, len(lines)):
            l = lines[i][0]
            cv.line(cdstP, (l[0], l[1]), (l[2], l[3]), (0,0,255), 3, cv.LINE_4)
    
    cv.imshow("Source", gFrame)
    cv.imshow("Detected Lines (in red) - Probabilistic Line Transform", cdstP)

    cv.waitKey()
    return 0

def main():
    capture = cv.VideoCapture(0)  # open the default camera

    while True:

        ret, frame = capture.read()  # read a frame from the camera

        if not ret:
            print("Can't receive the capture frame. (Stream end)")
            break

        gFrame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)  # convert the frame to grayscale
        cv.imshow('frame', gFrame)  # display the resulting frame

        if is_music(gFrame):
            Rythym.get_music(gFrame)  # call the get_music function from the Rythym script

        if cv.waitKey(1) == ord('q'):  # wait for 'q' key to exit
            break
    capture.release()#releases camera meaning stream is stopped
    cv.destroyAllWindows()#closes all the windows opened by opencv

if __name__ == "__main__":
    is_music(None)