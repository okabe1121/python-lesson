#日付を振ってみる
import datetime

#特定の日付の作り方
day = datetime.date(2011,1,22)
print(day)

#今日の日付の作り方
today = datetime.date.today()
print(today)
#日付型同士引き算ができる
#引き算した結果はtimedelta型という型になる
diff = today - day
print(diff.days)
diff.days


#日付型が持つweekdayメソッドはその日
#何曜日なのか0から6の数値で返す
print(day.weekday())
print(today.weekday())

#日付型とweekdayメソッド
# year,month,day変数を使って
#今日は〇年〇月〇日〇曜日ですと出力しよう
y = today.year
m = today.month
d = today.day
week = ["月","火","水","木","金","土","日"]
youbi = week[today.weekday()]
print(f"今日は{y}年{m}月{d}日{youbi}曜日です")
