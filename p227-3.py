"""
ユーザーに名前、年齢を入力させ
既存の社員.xlsxに情報を追加していく
"""
import openpyxl

name = input("名前を入力")
age = input("年齢を入力")

wb = openpyxl.load_workbook("file/社員.xlsx")
ws = wb.active

#最終行を取得しよう
last_line = ws.max_row
#print(last_line)

#番地指定して書き込もう(cellメソッド推奨)
ws.cell(row=last_line+1,
        column = 1,
        value = name)
ws.cell(row=last_line+1,
        column = 2,
        value = age)

#保存（同じ名前なら上書き保存)
wb.save("file/社員.xlsx")

# 既存のワークブックを開きシートをアクティブに