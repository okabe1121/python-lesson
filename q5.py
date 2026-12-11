"""
素数判定プログラム
for文、if文、例外処理などの復習問題です。
2～100までの整数を入力させ、以下の条件に従って結果を表示するプログラムを作成してください。
素数の場合：「素数です」
素数ではない場合：「素数ではありません」
2～100の範囲外の場合：「正しい数値を入力してください」
整数に変換できない文字列や小数が入力された場合は、例外処理を行い「整数を入力してください」と表示する。

※素数とは、1より大きい整数で、
1と自分自身以外の正の整数では割り切れない数のことです。
"""
so = 0
try:
    num = int(input("2から100までの整数を入力してください"))
except:
    ValueError
    print("整数を入力してください")  
if 1 < num < 101:
        for val in range(2,101):
            if num % val == 0:
                so += 1
        if so == 1:
            print("素数です")
        else:
            print("素数ではありません")
else:
        print("正しい数値を入力してください")






"""  解答例
num = int(input("2から100までの整数を入力"))

# 割れるか判断
for val in range(2,num+1):
    if num % val == 0:
        # print(f"{val}で割れる")
        break

if val == num:
    print("素数です")
else:
    print("素数ではありません")
"""





"""  解答例２
try:
    num = int(input("2から100までの整数を入力"))
except ValueError:
    print("整数を入力してください")
else:
    if num < 2 or num >= 100:
        print("正しい数値を入力してください")
    else:
        # 割れるか判断
        for val in range(2,num+1):
            if num % val == 0:
                print(f"{val}で割れる")
                break
        if val == num:
            print("素数です")
        else:
            print("素数ではありません")
"""