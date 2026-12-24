"""
train_lineフォルダ内の
tobuから始まるテキストファイルにある
「東武伊勢崎線」を「東京スカイツリーライン」
に置き換え、今のファイル名の前にnewをつけて
保存する
"""
import glob
import os

kekka = glob.glob(f"file/train_line/tobu*")

for val in kekka:
    with open(val,"r",encoding="utf8") as fb:
        fp = fb.read()
        fp2 = fp.replace("東部伊勢崎線","東京スカイツリーライン"
                         )
        with open(f"{os.path.dirname(val)}/new{os.path.basename(val)}","w",encoding="utf8") as fb2:
            fb2.write(fp2)


