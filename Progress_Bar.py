from tkinter import *
from tkinter import ttk
import time

win = Tk()
win.title("Progress Bar")
win.geometry("350x250")

def Start():
    # for i in range(5):
    #     progress['value']+=20
    #     win.update_idletasks()
    #     time.sleep(1)
    progress.start(2)
    
def Stop():
    progress.stop()

progress = ttk.Progressbar(win,orient=HORIZONTAL,length=300)
progress.pack(pady=40)

start = Button(win,text="Start",fg="white",bg="blue",font=("times",15,"bold"),command=Start)
start.pack(pady=20)

stop = Button(win,text="Stop",fg="white",bg="red",font=("times",15,"bold"),command=Stop)
stop.pack(pady=10)

win.mainloop()