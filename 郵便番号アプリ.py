import tkinter as tk
import tkinter.ttk as ttk
import requests
import webbrowser

root = tk.Tk()
root.title("郵便番号検索アプリ")
root.minsize(500,300)
f = ("",20,"")

def search1():
    code = box.get()
    res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={code}")
    try:
        loc3 = (res.json()["response"]["location"][0]["prefecture"])
        label2["text"] = (loc3)
    except KeyError:
        label2["text"] = ("そんな住所は存在しません")

def search2():
    code = box.get()
    res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={code}")
    try:
        loc = (res.json()["response"]["location"][0]["city"])
        label2["text"] = (loc)
    except KeyError:
        label2["text"] = ("そんな住所は存在しません")

def search3():
    code = box.get()
    res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={code}")
    try:
        loc2 = (res.json()["response"]["location"][0]["town"])
        label2["text"] = (loc2)
    except KeyError:
        label2["text"] = ("そんな住所は存在しません")

def search4():
    code = box.get()
    res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={code}")
    try:
        loc = (res.json()["response"]["location"][0]["city"])
        loc2 = (res.json()["response"]["location"][0]["town"])
        loc3 = (res.json()["response"]["location"][0]["prefecture"])
        label2["text"] = (loc3,loc,loc2)
    except KeyError:
        label2["text"] = ("そんな住所は存在しません")


def search5():
    code = box.get()
    res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={code}")
    try:
        loc = (res.json()["response"]["location"][0]["city"])
        loc2 = (res.json()["response"]["location"][0]["town"])
        loc3 = (res.json()["response"]["location"][0]["prefecture"])
        from urllib.parse import quote
        loc4 = (f"{loc3}{loc}{loc2}")
        url = "https://www.google.com/maps/search/?api=1&query=" + quote(loc4)
        webbrowser.open(url)
    except KeyError:
        label2["text"] = ("そんな住所は存在しません")


label1 = tk.Label(text="郵便番号を入力",font=("",25,""))
box = ttk.Entry(font=f,justify="right",width=8)
bt1 = tk.Button(font=f,text="県",command=search1)
bt2 = tk.Button(font=f,text="市",command=search2)
bt3 = tk.Button(font=f,text="町",command=search3)
bt4 = tk.Button(font=f,text="全部",command=search4)
bt5 = tk.Button(font=f,text="Googleマップで検索",command=search5)
label2 = tk.Label(text="ここに表示されます",font=f)




label1.pack()
box.pack(pady=(10,0))
bt1.place(x=50,y=100)
bt2.place(x=160,y=100)
bt3.place(x=270,y=100)
bt4.place(x=380,y=100)
label2.pack(pady=(90.10))
bt5.place(x=120,y=220)

root.mainloop()