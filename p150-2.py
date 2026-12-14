"""
ハイフン区切りで生年月日を入力
と表示して待機（入力例：1978=4=26）
あなたは〇曜日生まれです。
今日まで〇日生きています。
と表示する。
"""
import datetime
seinen = input("ハイフン区切りで生年月日を入力")
seinen2 = seinen.split("-")
#print(seinen2) #文字列が3つ入ったリスト
li = []
for val in seinen2:
    li.append(int(val))
b_day = datetime.date(li[0],li[1],li[2])
print(b_day)

#曜日の計算
week = ["月","火","水","木","金","土","日"]
youbi = week[b_day.weekday()]
print(f"あなたは{youbi}曜日生まれです。")

#何日生きているか計算
today = datetime.date.today()
diff = today - b_day
#これはtimedelta型
print(f"あなたは今日まで{diff.days}です")
