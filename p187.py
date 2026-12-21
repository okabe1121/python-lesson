import json

info = {"id":6001,
        "name":"山口恭平",
        "age":19}

with open("file/myuser.json","w",encoding="utf8") as file:
    json.dump(info,file,ensure_ascii=False)


