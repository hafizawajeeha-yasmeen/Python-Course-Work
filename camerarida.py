import cv2

videoCaptureObject = cv2.VideoCapture(0)
result = True
while(result):
    ret,frame = videoCaptureObject.read()
    cv2.imwrite("NewPicture5.jpg",frame)
    result = False
videoCaptureObject.release()
print("Picture Saved")
cv2.destroyAllWindows()

