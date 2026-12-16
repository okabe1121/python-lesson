import tkinter as tk
import math

root = tk.Tk()
root.title("わりかんアプリ")
root.minsize(300,300)
f = ("",20,"")
wari = 0

def text():
    try:
        price = int(box1.get())
        count = int(box2.get())
        wari = math.ceil(price / count)
        moji["text"] = f"1人当たり{wari}円です"
        moji["font"] = font=f
        moji2["text"] = text=f"余りは{(wari*count)-price}円です"
        moji2["font"] = font=f
        
    except ValueError:
        print("金額か人数が正しくありません")

label1 = tk.Label(text="金額",font=f)
label2 = tk.Label(text="人数",font=f)
box1 = tk.Entry(font=f,width=10)
box2 = tk.Entry(font=f,width=10)
button = tk.Button(text="計算する",font=f,command=text)

moji = tk.Label()
moji2 = tk.Label()

label1.place(x = 30,y = 20)
label2.place(x = 30,y = 60)
box1.place(x = 120,y = 20)
box2.place(x = 120,y = 60)
button.place(x = 90,y = 100)
moji.place(x = 20,y = 160)
moji2.place(x=50,y=200)

#画面を消さないおまじない
root.mainloop()