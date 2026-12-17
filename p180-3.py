"""
「名前を入力してください」と表示して待機
fileフォルダのuser.txtに、
今日の日付を取得して
今日の日付・入力した名前を
追記モード（改行つき）で保存
何度かプログラムを実行し名前が追記されているか
確認しましょう
"""
import datetime 

today = datetime.date.today()
name = input("名前を入力してください")
with open("file/user.txt","a",encoding="utf8") as fp:
    fp.write(f"{today}-{name}\n")
    
