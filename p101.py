test = range(5)
#↑０から５のいつ手前（つまり４）までの
#整数のリスト（みたいなもの）
#を作る関数
#[0,1,2,3,4]とほぼ同じ

for val in range(5):
    print(f"{val}番")

#55番から65番まで出力する
for val in range(55,66):
    print(f"{val}番")

#１番から９番まで出力する
for val in range(1,10,2):
    print(f"{val}番")

#カウントダウンしてみる（10から1まで）
for val in range(10,0,-1):
    print(f"{val}番")

