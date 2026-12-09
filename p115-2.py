"""
「合言葉を入力してください」と表示して待機
ユーザーが「猫」「ねこ」「ネコ」の
いずれかを入力した場合は「いらっしゃいませ」
そうではない場合は再度、
「合言葉を入力してください」と表示して待機
"""
li = ["猫","ねこ","ネコ","CAT","cat"]
code = ""
count = 0
while True:
    code = input("合言葉を入力してください")
    if code in li:
        print("いらっしゃいませ")
        break
    elif count < 3:
        count += 1
    else:
        print("合言葉を一定回数以上間違えました")
        break
