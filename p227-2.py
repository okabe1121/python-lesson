"""
ユーザーに名前、年齢を入力させ
「名前」「年齢」
のような形式でexcelファイルに保存する
新規でワークブックを作り。社員.xlsxで保存
"""
import openpyxl

name = input("名前を入力")
age = input("年齢を入力")

# Excelファイルを作成
wb = openpyxl.Workbook()
ws = wb.active

# 番地指定で書き込む
ws["A1"] = "名前"
ws["B1"] = "年齢"

ws["A2"] = name
ws["B2"] = age

# 社員.xlsx という名前で保存
wb.save("file/社員.xlsx")

