"""
animals.jsonを読み込み
01.deer
02.frog
03.rabit
と順番にforを使って表示しよう
"""
import json

with open("file/animals.json","r",encoding="utf8") as fp:
    data = json.load(fp)

print(type(data))
print(type(data["animals"]))

for val in data["animals"]:
    #print(val) #これは辞書型
    print(f"{val["id"]}.{val["name"]}")

# 辞書のfor文でやる場合
for k,v in data.items():
    for val in v:
        print(f"{val["id"]}.{val["name"]}")
        