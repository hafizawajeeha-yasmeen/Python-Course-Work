import pyautogui
import cv2
from PIL import ImageGrab
import time
from pynput import keyboard
while True:
    # The event listener will be running in this block
    with keyboard.Events() as events:
    # Block at most one second
        event = events.get(5.0)
        if event is None:
            print('You did not press a key within 5 second')
            print("Please focus on your work!")
            myScreenshot = pyautogui.screenshot()
            im = ImageGrab.grab()
            myScreenshot = r"C:\Users\aKbar aLi\Desktop\Python\%s.png" %int(time.time())
            im.save(myScreenshot,'PNG')   
            videoCaptureObject = cv2.VideoCapture(0)
            result = True
            while(result):
                ret,frame = videoCaptureObject.read()
                mypicture=r"C:\Users\aKbar aLi\Desktop\%s.png" %int(time.time())
                cv2.imwrite(mypicture,frame)
                result = False
                videoCaptureObject.release()
                print("Picture Saved")
                # cv2.destroyAllWindows()   Now It will execute Infinite Times
        else:
            print('Received event {}'.format(event))

