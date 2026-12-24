import openpyxl

no = input("社員番号入力")
name = input("名前入力")
dept = input("部署入力")

title = ["従業員番号","氏名","部署名"]
content = [no,name,dept]
input_lists = [title,content]

wb = openpyxl.Workbook()
ws = wb.active

row = 0

for val in input_lists:
    row += 1
    column = 0
    for val2 in val:
        column += 1
        ws.cell(row=row,column=column,value=val2)

wb.save("file/従業員情報.xlsx")