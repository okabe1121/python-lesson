#ファイルやフォルダがあるか調べる
#あればTrue,なければFalse
import os
print(os.path.exists("file"))
# ↑mypython直下にfileフォルダがあるかどうか

#1224フォルダにp227.pyがあるかどうか
print(os.path.exists("1224/p227.py"))

# 1225フォルダ内のdemo.txtがあれば削除する
# なければ「ファイルがありません」と表示
if os.path.exists("1225/demo.txt"):
    os.remove("1225/demo.txt")
else:
    print("ファイルがありません")

#1225内のlog.txtをlog2026.txtに変更する
if os.path.exists("1225/log.txt"):
    try:
        os.rename("1225/log.txt","1225/log2026.txt")
    except FileExistsError:
        print("同盟のファイルがあるので変更できません")
else:
    print("ファイルがありません")
