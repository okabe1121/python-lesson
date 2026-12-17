import csv
with open("file/user_list.csv","r",encoding="utf8") as fp:
    items = csv.reader(fp)
    next(items) #１行飛ばす
    print(items)
    for val in items:
        #購入金額60万以上の人の名前を表示
        if int(val[3]) >= 600000:
           print(val[1],val[2])
    