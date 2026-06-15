import cv2 as cv
import tkinter as tk

density = " .,:ilwW"

def convert2gray(img):
    return cv.cvtColor(img,cv.COLOR_BGR2GRAY)

def asciify(img):
    ascii_str = ""
    for row in img:
        for pixel in row:
            ascii_str += density[int(pixel/255*(len(density)-1))]
        ascii_str += "\n"
    return ascii_str
        

def display_ascii(img):
    root = tk.Tk()
    width = root.winfo_screenwidth()
    height = root.winfo_screenheight()

    ascii_width = width//6
    ascii_height = height//10

    dimensions = (ascii_width,ascii_height)

    root.configure(bg = 'black')
    root.geometry(f'{width}x{height}')
    resized_img = cv.resize(img,dimensions,interpolation=cv.INTER_AREA)

    greyImg = convert2gray(resized_img)
    asciiImg = asciify(greyImg)

    label = tk.Label(root,text=asciiImg,font = ("Courier New" ,6), bg = 'black', fg = 'white', justify= 'left')
    label.pack()
    root.mainloop()


img = cv.imread('Images/lock.jpg')
display_ascii(img)
