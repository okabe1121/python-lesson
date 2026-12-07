#1から100までの数値で
#3と4で割り切れるものを表示する
#(3と4の公倍数)
#3と4の公倍数をすべて足した値を最後に出力
kei = 0
for val in range(1,101):
    if val % 3 == 0 and val % 4 == 0:
        kei = kei + val
        print(f"{val}は割り切れる")
print(f"合計は{kei}です")

#2通り目
total = 0
for val in range(1,101):
    if val % 3 == 0 and val % 4 == 0:
        total += val #p82の計算方法
print(f"合計は{total}です")


