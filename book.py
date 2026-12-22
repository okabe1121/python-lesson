import requests

title1 = input("ISBNを入力")

url = (f"https://api.openbd.jp/v1/get?isbn={title1}")
res = requests.get(url)
data = res.json()

print(res)
resulet = data[0]["summary"] #共通部分は毎回書く
print(f"タイトル:{resulet["title"]}")
print(f"出版社：{resulet["publisher"]}")
print(f"出版年月：{resulet["pubdate"][:4]}年{resulet["pubdate"][4:]}月")
print(f"作家名：{resulet["author"]}")



