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
goal = 40
count = 1
while goal > 0:
    dai = r.randint(1,6)
    print(f"{dai}マス進みます")
    goal -= dai
    print(f"残り{goal}マスです")
    count += 1
    time.sleep(1)

print(f"{count}回目でゴールした")
