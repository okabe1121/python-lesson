"""
数値1を入力と表示して待機
数値2を入力を表示して待機
数値1÷数値2を小数点第二までに四捨五入して表示
まずは性善説でプログラム
エラーが出そうな場所も考えてtryに入れよう
else,finallyはあってもなくてもOK
"""
try:
    score1 = float(input("数値1を入力"))
    score2 = float(input("数値2を入力"))
    total = round(score1 / score2,2)
    print(total)
except NameError:
    print("エラー名(N)")
    print("数値を入力してください")
except ValueError:
    print("エラー名(V)")
    print("数値を入力してください")
except ZeroDivisionError:
    print("数値2に0は入れないでください")
