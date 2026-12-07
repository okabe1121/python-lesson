#appendメソッド（指定した値を追加する）
li = [10,20,30,]
li.append(100)
print(li)
#結果　[10, 20, 30, 100]

#extendメソッド（末尾に別のリストを追加）
li = [10,20,30]
li2 = [40,50]
li.extend(li2)
print(li,)
#結果　[10, 20, 30, 40, 50]

#countメソッド（リスト内の指定した値の個数の表示）
li = [7,7,4,7,3,2,8,7,4]
print(li.count(7),"個")
#結果　4個

#removeメソッド（リストから指定した値を削除）
li = [10,20,30]
li.remove(20)
print(li)
#結果　[10, 30]

#popメソッド（リストから指定したインデックス（何番目）を削除）
li = [10,20,30]
li.pop(2)
print(li)
#結果　[10, 20]

#indexメソッド（指定した要素が何番目にあるか調べる）※開始は０から
li = [10,20,30]
print(li.index(20),"番目です")
#結果　1番目です

#sortメソッド(リストを昇順（降順）に入れ替える)
li = [1,2,6,1,4,1,5,3,2,4,2]
li.sort()#昇順
print(li)#
#結果　[1, 1, 1, 2, 2, 2, 3, 4, 4, 5, 6]

li.sort(reverse=True)#降順
print(li)
#結果　[6, 5, 4, 4, 3, 2, 2, 2, 1, 1, 1]

#split関数（文字列を指定した文字で区切ってリストにする）
text = "apple orange banana"
result = text.split(" ")
print(result)
#結果 ['apple', 'orange', 'banana']