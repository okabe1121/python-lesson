import xml.etree.ElementTree as ET

tree = ET.parse("file/read.xml")
#何型か表示してみる
print(type(tree)) #XML型
root = tree.getroot()
#今度は何型か確認
print(type(root)) #XMLの内部型(for文が使える)

for val in root:
    print(type(val)) #XMLの内部型
    print(val.text)

