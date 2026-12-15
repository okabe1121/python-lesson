import tkinter
import random

li = ["大吉","中吉","吉","小吉","凶"]

#関数を作る（とりあえずターミナルに表示）
def test():
    moji["font"] = font=("",20,"")
    moji["bg"] = "#f0f8ff" 
    moji["text"] = f"今日の運勢は{random.choice(li)}です",

root = tkinter.Tk()
root.title("アプリのタイトル")
root.minsize(320,240)

btn = tkinter.Button(text="占う",
                     font=("",20,""),
                     bg="#ff3300",
                     command=test)

btn.pack()

#ラベル型（最初は何も表示されない）を作る
moji = tkinter.Label()
moji.pack()


root.mainloop()