#open関数でファイルを開く
fp = open("file/test.txt",encoding="utf8")

#ファイル型のメソッドrwadで中身を読み込む
data = fp.read() #文字列型で受け取れる

#とりあえずprintしてみる
print(data)
""" 結果
中村太郎
田中花子
佐々木乗
高橋慶介
"""
#忘れずにファイルを閉じましょう
fp.close()
