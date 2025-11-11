from PIL import ImageGrab
import time

while True:
    im = ImageGrab.grab()
    fname = r"C:\Users\aKbar aLi\Desktop\Python\%s.png" %int(time.time())
    im.save(fname,'PNG') 