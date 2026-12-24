"""
station.txtを開き
「池袋駅」をすべて「東池袋駅」に置き換え
statino2.txtの名前で保存する
"""
#まず開く
with open("file/station.txt",encoding="utf8") as fp:
    #fpはファイル型
    temp = fp.read()
    #tempは文字列ということはreplaceが使える
    #tamp2に池袋を東池袋に変えた文字列を代入
temp2 = temp.replace("池袋","東池袋")
print(temp2)

#wモードでファイルを開き保存する
with open("file/station2.txt","w",encoding="utf8") as fp:
    fp.write(temp2)

