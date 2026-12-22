import openpyxl

wb = openpyxl.load_workbook("file/資料.xlsx")
ws = wb.active
ws = wb["WEBデザイン"]
#　↑別のシートを指定したいとき

for val in ws.values:
    print(val[1])
print(type(val))