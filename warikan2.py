import tkinter as tk
import math

root = tk.Tk()
root.title("わりかんアプリ")
root.minsize(400,300)
root.resizable(False, False)
# ↑サイズ変更縦横ともに禁止する

def text():
    bo1 = int(box1.get())
    bo2 = int(box2.get())
    wari = math.ceil(bo1 / bo2)
    moji3["text"] = f"1人当たり{wari}円です"

#フォント設定用のタプル（タプルはマルかっこなくてもOK）
# 特に意味はないけどフォントサイズも指定してみた
f = "HGS明朝E",15,""

moji1 = tk.Label(text="金額",font=f)
moji2 = tk.Label(text="人数",font=f)

# ここ二つはおまけ
moji1_2 = tk.Label(text="円",font=f)
moji2_2 = tk.Label(text="人",font=f)

box1 = tk.Entry(font=f,justify="right")
box2 = tk.Entry(font=f,justify="right")
# justify="right"で右揃えに

btn = tk.Button(text="計算する",font=f,command=text)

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
# 下の要素と10ピクセル話すという意味になります

moji3.pack()

root.mainloop()