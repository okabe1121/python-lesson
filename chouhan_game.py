"""
「丁か半か？」と表示して待機
（丁半どちらかも文字を入力するものとする）
さいころAを振り出目を表示
さいころBを振り出目を表示
合計が偶然なら丁、奇数なら半
ユーザーの入力に合わせてあたり・はすれを表示
"""

#解答例
import random as r
ans = input("丁か半か？")

a = r.randint(1,6)
print(f"さいころA：{a}")

b = r.randint(1,6)
print(f"さいころB：{b}")

total = a + b

if total %2 == 0:
    result = "丁"
else:
    result = "半"

print(f"合計{total}で「{result}」")

if ans == result:
    print("あたり")
else:
    print("はずれ")

""" 自解答
import time
import random as r
kake = input("丁か半か？=>")

if kake == "丁":
    daice1 = r.randint(1,6)
    print(f"1回目：{daice1}")
    daice2 = r.randint(1,6)
    print(f"2回目：{daice2}")
    kei = daice1 + daice2
    print(f"合計:{kei}")
    if kei % 2 == 0:
        print("結果：丁")
        print("あたり")
    else:
        print("結果：半")
        print("はずれ")

elif kake == "半":
    daice1 = r.randint(1,6)
    print(f"1回目：{daice1}")
    daice2 = r.randint(1,6)
    print(f"2回目：{daice2}")
    kei = daice1 + daice2
    print(f"合計:{kei}")
    if kei % 2 == 0:
        print("結果：丁")
        print("はずれ")
    else:
        print("結果：半")
        print("あたり")
else:
    print("丁か半を選んで下さい")
"""