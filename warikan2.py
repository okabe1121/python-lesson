import tkinter as tk
import math

def calc():
    moji3["fg"] = "#000000"
    #金額取得して整数化
    try:
        price = int(box1.get())
        count = int(box2.get())
    except ValueError:
        moji3["text"] = "金額と人数は整数で入力してください"
        moji3["fg"] = "#ff0000"
    else:
        pay = math.ceil(price / count)
        amari = pay * count - price
        moji3["text"] = f"一人あたり{pay}円です。({amari}円余り)"

root = tk.Tk()
root.title("わりかんアプリ")
root.minsize(400,300)
root.resizable(False, False)
# ↑サイズ変更縦横ともに禁止する

#フォント設定用のタプル（タプルはマルかっこなくてもOK）
# 特に意味はないけどフォント種類も指定してみた
f = "HGS明朝E",15,""

moji1 = tk.Label(text="金額",font=f)
moji2 = tk.Label(text="人数",font=f)

# ここ二つはおまけ
moji1_2 = tk.Label(text="円",font=f)
moji2_2 = tk.Label(text="人",font=f)

box1 = tk.Entry(font=f,justify="right")
box2 = tk.Entry(font=f,justify="right")
# justify="right"で右揃えに

btn = tk.Button(text="計算する",font=f,command=calc)

moji3 = tk.Label(text="ここに割り勘の結果が出ます",font=f)

moji1.place(x=20,y=20)
moji2.place(x=20,y=60)
box1.place(x=100,y=20)
box2.place(x=100,y=60)
moji1_2.place(x=320,y=20)
moji2_2.place(x=320,y=60)

btn.pack(pady=(100,10))
# ↑padyオプションで画面上からの距離、下の要素への距離を指定できます
# この場合、ボタンを画面上から100ピクセルの位置に
# 下の要素と10ピクセル離すという意味になります

moji3.pack()

root.mainloop()