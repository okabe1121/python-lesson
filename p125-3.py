"""
時給と勤務時間を受け取り
給与を返す関数saralyを作ってください

時給と勤務時間をカンマ区切りで入力させ
給与を計算。「給与は〇円です」と表示しましょう
"""
def saraly(k,z):
    total = k * z
    return total

data = input("時給と勤務時間を入力してください")
#splitメソッドは引数で指定した文字で
#区切ってリストにする関数
li = data.split(",")

print(li) #0番目に時給、1番目に勤務時間
total = saraly(int(li[0]),int(li[1]))
# ↑引数を数値化する必要がある

print(f"給与は{total}円です")