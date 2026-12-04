score = int(input("点数を入力=>"))
if  0 <= score <=100:
    if score >= 80:
        print("合格")
    else:
        print("不合格")
else:
    print("ありえない点数です")