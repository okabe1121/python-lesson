#tkinterで画像を表示しよう
import tkinter as tk
root = tk.Tk()
root.title("画像表示")
root.minsize(400,300)

dodai = tk.Canvas(width=160,
                  height=210)
p = tk.PhotoImage(file="inu.png") 

#fileオプションでファイル名を指定
dodai.create_image(0,0,image=p,anchor=tk.NW)

#座標指定した後
#imageオプションで画像を指定
#anchorオプションで起点を変更
dodai.place(x = -80,y = 20)

#おまじない
root.mainloop()
