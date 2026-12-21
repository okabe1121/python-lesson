import xml.etree.ElementTree as ET

root = ET.Element("items")
item = ET.Element("item")
root.append(item)
val = ET.SubElement(item,"name")
val.text = "はじめてのPython"

tree = ET.ElementTree(root)
tree.write("file/write.xml",encoding="utf8")