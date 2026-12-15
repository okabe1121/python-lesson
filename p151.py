#GUIを作ろう
import tkinter
import random
#最初は画面型を作る
root = tkinter.Tk()

#メソッドで画面を整える
root.title("アプリのタイトル")
root.minsize(320,240)

#ただの文字/label型を作る
moji = tkinter.Label(text = "こんにちは",font=("",20,""),bg="#ff3300")
moji.pack()
moji.place(x=0,y=100)

#今日の運勢は〇〇ですと表示するには？
li = ["大吉","中吉","吉","小吉","凶"]
kekka = random.choice(li)
moji3 = tkinter.Label(text =f"運勢は{kekka}です",font=("",20,""))
moji3.pack()

moji2 = tkinter.Label(text = "さようなら",font=("",20,""))

#画面を消さないおまじない
root.mainloop()
