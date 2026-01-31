from tkinter import *


count = 0

def count_click():
        global count
        count += 1
        count_label.config(text=f"Cookies: {count}")


def reset_count():
        global count
        count = 0
        count_label.config(text=f"Cookies: {count}")



window=Tk()
window.title("Cookie Clicker")
window.geometry("720x480")
window.iconbitmap("biscuit.ico")
window.config(background="#D2691E")

frame=Frame(window, bg="#D2691E",bd=0)


width=300
height=300
image=PhotoImage(file="boite-a-cookies.png").zoom(10).subsample(30)
canvas=Canvas(frame, width=width, height=height, bg="#D2691E",bd=0,highlightthickness=0)
canvas.create_image(width/2, height/2-60, image=image)

button=Button(frame, text="Click me!", font=("Arial", 14), bg="#FFFFFF", fg="#D2691E", bd=2, relief="solid",command=count_click)

count_label=Label(frame, text="Cookies: 0", font=("Arial", 14), bg="#D2691E", fg="white")

button2=Button(frame, text="Reset me!", font=("Arial", 14), bg="#FFFFFF", fg="#D2691E", bd=2, relief="solid",command=reset_count)


canvas.pack()
count_label.pack()
button.pack()
button2.pack(pady=10)
frame.pack(expand=YES)
window.mainloop()