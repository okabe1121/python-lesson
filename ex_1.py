#文字列を置き換えるメソッド
t1 = "pyhton"
#pをjに置き換えてみる
t1_new = t1.replace("p","j")
print(t1_new)

#全角文字列の置き換え
t2 = "田中誠"
#田中を佐々木に置き換える
t2_new = t2.replace("田中","佐々木")
print(t2_new)

#複数該当箇所があった時
t3 = "tanaka"
#aをeに置き換える
t3_new = t3.replace("a","e")
#第3引数を省略すると全部書き換え
t3_new2 = t3.replace("a","e",2)
#第3引数で先頭から何個書き換えるか指定
print(t3_new,t3_new2)