"""
名前と郵便番号をユーザーが「入力
既存ファイルの住所録.xlsxに
名前、郵便番号、都道府県、市町村、町名を
APIで検索して入力、上書き保存してください
(for文使っても個別指定でOK)
API検索は1221フォルダ内p157改良版.pyを
参考にしよう
"""
import openpyxl
import requests

name = input("名前入力")
num = input("郵便番号を入力")
res = requests.get(f"https://geoapi.heartrails.com/api/json?method=searchByPostal&postal={num}")

try:
    num2 = ken = res.json()["response"]["location"][0]["postal"]
    ken = res.json()["response"]["location"][0]["prefecture"]
    city = res.json()["response"]["location"][0]["city"]
    town = res.json()["response"]["location"][0]["town"]
except KeyError:
    print("そんな住所は存在しません")

wb = openpyxl.load_workbook("file/住所録.xlsx")
ws = wb.active
last_line = ws.max_row

try:
    ws.cell(row=last_line+1,column=1,value=name)
    ws.cell(row=last_line+1,column=2,value=num2)
    ws.cell(row=last_line+1,column=3,value=ken)
    ws.cell(row=last_line+1,column=4,value=city)
    ws.cell(row=last_line+1,column=5,value=town)
except NameError:
    pass

wb.save("file/住所録.xlsx")