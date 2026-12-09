li = [100,200,300]
# 順番「100円」「200円」と出力しよう
for val in li:
    print(f"{val}円")
    if val == 200:
        break

dic = {"りんご":120,
       "バナナ":80,
       "みかん":50}
#りんごは120円、バナナは80円と出力
for val in dic:
    print(f"{val}は{dic[val]}円")
    #print(f"{val}は{dic.get(val)}円")

for k,v in dic.items():
    #一つ目の変数にキー
    #二つ目の変数に値が入る
    print(f"{k}は{v}円")
