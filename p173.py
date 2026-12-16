#平均値を求めるためstatisticsモジュールを使う
import statistics as st
#result.txtを開く
#for文で1行ずつ表示
total = 0
goukaku = []

fp = open("file/result.txt","r",encoding="utf8")
for val in fp:
    line = val.strip().split(" ")
    ten = int(line[-1])
    if ten >= 80:
        total += 1
        #total2 += ten
        goukaku.append(ten)

#平均値を求めるmean()
#ave = round(sum(goukaku)/len(goukaku),0)
ave = round(st.mean(goukaku),1)

print(f"80点以上は{total}人です")
print(goukaku)
print(f"合格者の最高点は{max(goukaku)}点、平均点は{ave}点です")

#ファイルを閉じる
fp.close()