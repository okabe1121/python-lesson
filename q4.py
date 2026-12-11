"""
カンマ区切りで数値を入力してくださいと表示して待機
ユーザー入力例：8,10,7,98,20
最大値は〇、最小値は〇ですと表示してください
splitメソッドで文字列をリストにした後
整数化する必要があります
できる方は例外処理にも挑戦しましょう
"""
total = 0
ka = (input("カンマ区切りで数値を入力してください"))
kazu = ka.split(",")
#print(kazu)
kei = []
for val in kazu:
    kei.append(int(kazu[0+total]))
    total += 1
kei.sort()
print(kei)
print(f"最大値は{kei[-1]}最小値は{kei[0]}です")

"""解答例
num = input("カンマ区切りで数値を入力してください")
li = num.split(",")

# このリスト内包とても便利（文字列を整数にしている）
li_num = [int(val) for val in li]

# max関数、min関数使っちゃおう
print(f"最大値は{max(li_num)}、最小値は{min(li_num)}")

#max関数、min関数を使わない場合
li_num.sort() #小さい順に並べる
print(f"最大値は{li_num[-1]}、最小値は{li_num[0]}")
"""