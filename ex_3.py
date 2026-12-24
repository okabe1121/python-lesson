#globモジュールを使ってみよう
import glob

#1224フォルダ内の.pyファイルを探す
kekka = glob.glob("1224/*")
print(kekka)

#p227を含むファイルを探す
kekka = glob.glob("1224/p227*.py")
print(kekka)

