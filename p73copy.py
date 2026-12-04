"""
キー英単語、値を日本語にして辞書を作成
辞書名（変数名）eiwaとする
「英単語を入力してください」と表示して待機
「catは猫です」のように表示する
"""
eiwa = {"cat":"猫",
        "sneak":"蛇",
        "apple":"りんご",
        "greap":"ぶどう",}

tan = input("英単語を入力してください")
kai = eiwa.get(tan,"未登録")
#　print(tan,"は",kai,"です")
print(f"{tan}は{kai}です")
