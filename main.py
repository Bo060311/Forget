import time
from playsound import playsound
import threading
c1 = "A little empathy-passion"
c2 = "A little empathy-tenge"
c3 = "It's one child the dream"
c4 = "It's one child the dream"
c5 = "I grew up my e-love girl"
c6 = "Only a little bit"
c7 = "ahh"
c8 = "I beaten up the dream"
c9 = "Threw it all away"
def lyc():
    global c1
    global c2
    global c3
    global c4
    global c5
    global c6
    global c7
    global c8
    time.sleep(9.99)
    for i1 in c1:
        print(i1,end="",flush= True)
        time.sleep(0.09)
    print()
    for i2 in c2:
        print(i2,end="",flush= True)
        time.sleep(0.09)
    print()
    time.sleep(0.02)
    time.sleep(0.02)
    for i3 in c3:
        print(i3,end="",flush= True)
        time.sleep(0.1)
    print()
    for i4 in c4:
        print(i4,end="",flush= True)
        time.sleep(0.075)
    print()
    time.sleep(0.03)
    for i5 in c5:
        print(i5,end="",flush= True)
        time.sleep(0.08)
    print()
    for i6 in c6:
        print(i6,end="",flush= True)
        time.sleep(0.1)
    print()
    for i7 in c7:
        print(i7,end="",flush= True)
        time.sleep(0.3)
    print()
    time.sleep(0.23)
    for i8 in c8:
        print(i8,end="",flush= True)
        time.sleep(0.089)
    print()
    time.sleep(0.025)
    for i9 in c9:
        print(i9,end="",flush= True)
        time.sleep(0.1)
def music():
    playsound(r"D:\Python-learning\Song\forget\Forget (mp3cut.net).mp3")
t1 = threading.Thread(target=lyc)
t2 = threading.Thread(target=music)
t1.start()
t2.start()
        