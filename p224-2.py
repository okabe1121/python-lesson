import openpyxl

wb = openpyxl.load_workbook("file/テスト結果.xlsx")
ws = wb.active
total = 0

for val in ws.values:
    total = val[1]+val[2]+val[3]
    try:
        if total >= 240:
            print(val[0]) 
    except TypeError:
        #print("文字列なので比べられない")
        pass


