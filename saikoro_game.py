"""
サイコロを3回振る
出た目を出力
出力イメージ「1回目:5、2回目:1」
出た目の合計を出力
出力イメージ「合計：14です」
合計が10以上なら「あなたの勝ち」
10未満なら「あなたの負け」と表示
"""
import random as r
import time
li = []
total = 0
for val in range(3):
    dai = r.randint(1,6)
    li.append(dai)
    total += dai
print(f"1回目:{li[0]}、2回目:{li[1]}、3回目:{li[2]}")
kei = sum(li)
print(f"合計:{sum(li)}")
time.sleep(1)
if kei >= 10:
    print("あなたの勝ち")
else:
    print("あなたの負け")
