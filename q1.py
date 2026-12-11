"""
辞書、for文、辞書のメソッドの復習
クイズプログラム
以下の辞書を使ってください
問題文（キーを表示）して待機
ユーザーの入力が正しければ「正解」と表示
間違っていれば「残念答えは〇〇です」と表示
出題後、〇問正解しました。と表示。
全問正解の時は「おめでとうございます」と表示
なお、辞書に問題を追加しても正しく動作するプログラムにしてください。
"""
qestion = {"日本で一番高い山は?":"富士山",
           "日本で一番長い川は?":"信濃川",
           "日本で一番大きな湖は?":"琵琶湖"}

hu = 0
count = 0
for k,v in qestion.items():
    ans = input(k)
    if ans == v:
        print("正解")
        count += 1
    else:
        print(f"残念答えは{v}です")
        hu += 1
        
print(f"{count}問正解しました")
if hu == 0:
    print("おめでとうございます")



"""
count = 0
for k,v in qestion.items():
    #kに問題vに答えが入ります
    ans = input(k)
    if ans == v:
        print("正解です")
        count+=1
    else:
        print(f"残念答えは{v}です。")

print(f"{count}問正解しました。")

if count == len(qestion):
    print("全問正解です")
"""