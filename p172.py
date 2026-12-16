#open関数でファイルを開く
fp = open("file/test.txt",encoding="utf8")

#ファイル型とfor文を作ってみよう
for val in fp:
    print(f"{val.strip()}さん")
"""　結果
中村太郎さん
田中花子さん
佐々木乗さん
高橋慶介さん
"""
#最後にファイルを閉じる
fp.close()