
import tkinter as tk
from tkinter import messagebox
import webbrowser

# Webサイト一覧
sites = {
    "GitHub": "https://github.com/",
    "ChatGPT": "https://chatgpt.com/",
    "paiza": "https://paiza.jp/",
    "Google": "https://www.google.com/"
}

# チェックボックスの状態を保存
checks = {}

# ボタンを押したときの処理
def open_sites():

    selected = [
        name for name, var in checks.items()
        if var.get()
    ]

    if not selected:
        messagebox.showwarning(
            "確認",
            "Webサイトを選択してください"
        )
        return

    for name in selected:
        webbrowser.open(sites[name])



# メインウィンドウ
root = tk.Tk()
root.title("Web Launcher")
root.geometry("350x480")
root.resizable(False, False)

# タイトル
title = tk.Label(
    root,
    text="Web Launcher",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

# 説明
label = tk.Label(
    root,
    text="開きたいWebサイトを選択してください"
)
label.pack(pady=5)

# チェックボックス作成
for name in sites:

    var = tk.BooleanVar()
    checks[name] = var

    checkbox = tk.Checkbutton(
        root,
        text=name,
        variable=var,
        font=("Arial", 12)
    )

    checkbox.pack(anchor="w", padx=80, pady=5)


# すべて選択
def select_all():
    for var in checks.values():
        var.set(True)


# すべて解除
def deselect_all():
    for var in checks.values():
        var.set(False)


# ボタン
tk.Button(
    root,
    text="すべて選択",
    command=select_all,
    width=20
).pack(pady=5)

tk.Button(
    root,
    text="すべて解除",
    command=deselect_all,
    width=20
).pack(pady=5)

tk.Button(
    root,
    text="選択したサイトを開く",
    command=open_sites,
    bg="#2563EB",
    fg="white",
    width=25,
    height=2,
    font=("",15,"")
).pack(pady=15)


# アプリ起動
root.mainloop()