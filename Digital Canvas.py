import tkinter as tk
screen = tk.Tk()
screen.configure(bg="light grey")
screen.title("Digital Canvas")
screen.geometry("1000x1000")

pencolour = "black"
pensize = 25
lastx = None
lasty = None
def ChangePenColour():
    global pensize,pencolour,colours
    x=list1.curselection()
    if x:
        selectedcolour = colours[x[0]]
        print(selectedcolour)
        pencolour = selectedcolour
    else:
        pencolour = "white"
def Brush():
    global pensize
    pensize = 20
def Eraser():
    global pensize,pencolour
    list1.selection_clear(0, tk.END)
    pencolour = "white"
def Pen():
    global pensize
    pensize = 3
def Paint(event):
    global lastx, lasty, pencolour, pensize, colours
    ChangePenColour()
    pensize = s1.get()
    if lastx and lasty:
        canvas1.create_line(lastx, lasty, event.x, event.y,  width = pensize, fill= pencolour, capstyle= "round", smooth= True)
    lastx = event.x
    lasty = event.y
        
def Reset(event):
    global lastx, lasty
    lastx = None
    lasty = None
canvas1 = tk.Canvas(width=1000,height=800)
canvas1.place(x=0,y=200)

pen = tk.Button(text="Pen",font=("Arial",18), fg="black",bg="lightblue",width=5,height=1,command=Pen)
pen.place(x=30,y=100)

brush = tk.Button(text="Brush",font=("Arial",18), fg="black",bg="lightblue",width=5,height=1, command=Brush)
brush.place(x=150,y=100)

eraser = tk.Button(text="Eraser",font=("Arial",18), fg="black",bg="lightblue",width=5,height=1, command= Eraser)
eraser.place(x=270,y=100)
colours = ["red","orange","yellow","green","blue","purple","pink","black","grey","brown","indigo","lavender"]
list1 = tk.Listbox(width=30,height=10)
list1.place(x=400,y=20)

l1 = tk.Label(text="Enter your brush/pen size",font=("Arial",16), fg="black" ,bg="lightgrey",width=30,height=2)
l1.place(x=600,y=20)

s1 = tk.Scale(from_=1,to=100,length=300,orient=tk.HORIZONTAL)
s1.place(x=600,y=100)
for i in colours:
    list1.insert(tk.END, i)
canvas1.bind('<B1-Motion>', Paint)
canvas1.bind('<ButtonRelease-1>', Reset)
screen.mainloop()
