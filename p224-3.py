import openpyxl

wb = openpyxl.load_workbook("file/テスト結果.xlsx")
ws = wb.active

for val in ws.values:
    try:
        if sum(val[1:]) >= 240:
            print(val[0])
    except TypeError:
        pass