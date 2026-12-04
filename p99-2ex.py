"""
たい焼き１個１５０円
たこ焼き１個６００円
たい焼きとたこ焼きどちら？と表示して待機
何個買いますか？と表示して待機
合計〇円ですと表示
何円払いますかと表示
お金が足りないときは「お金が足りません」
そうでなければ「おつりは何〇円です」と表示
"""
count1 = 0

food = {"たい焼き":150,"たこ焼き":600}
order = input("たい焼きとたこ焼きどちら？")
count1 = int(input("何個買いますか？"))

price = food.get(order) * count1
kei = price

print(f"合計{kei}円です")
turi = int(input("何円払いますか？"))
turi2 = turi - kei
husoku = kei - turi
if turi2 >= 0:
    print(f"おつりは{turi2}円です")
else:
    print(f"お金が{husoku}円足りません")