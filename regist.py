import csv
import tkinter as tk

root = tk.Tk()
root.title("名前と年齢")
root.minsize(320,300)
f = ("HG行書体",20,"")

def text():
    with open("file/writer.csv","a",newline="",encoding="utf8") as fp:
        line = csv.writer(fp)
        name = box1.get()
        age = box2.get()
        line.writerow([name,age])


label1 = tk.Label(text="名前",font=f)
label2 = tk.Label(text="年齢",font=f)
box1 = tk.Entry(font=f,width=10,justify="right")
box2 = tk.Entry(font=f,width=10,justify="right")
button = tk.Button(font=f,text="登録",command=text)


label1.place(x=40,y=30)
label2.place(x=40,y=90)
box1.place(x=130,y=30)
box2.place(x=130,y=90)
button.place(x=110,y=140)

root.mainloop()