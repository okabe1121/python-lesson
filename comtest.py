#とりあえず画面作成
import tkinter as tk
import tkinter.ttk as ttk

root = tk.Tk()
root.title("コンボボックスを作る")
root.minsize(400,300)
f = ("",20,"")

def calc():
    ken = c.get()
    moji["text"] = f"{ken}が選択されました"

c = ttk.Combobox(font=("",20,""))
c["values"] = ("東京","埼玉","千葉")
c.current(1) #デフォルト表示を決める
c.pack()

#ボタンを一個作る
btn = tk.Button(text="ボタンだよ",command=calc,font=f)
btn.pack()

#ラベル型を作る
moji = tk.Label(text="選んだ県を表示するよ",font=f)
moji.pack()



#おまじない
root.mainloop()