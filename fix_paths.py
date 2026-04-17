#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import re

# 读取文件
with open('H:\\选品网站\\达生源网站\\wholesale\\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 修复路径
content = content.replace("../imageslamb/", "../images/lamb/")
content = content.replace("../imagescooked/", "../images/cooked/")
content = content.replace("../imagessauce/", "../images/sauce/")

# 写回文件
with open('H:\\选品网站\\达生源网站\\wholesale\\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("wholesale/index.html 路径修复完成")

# 同样处理 retail 版本
with open('H:\\选品网站\\达生源网站\\retail\\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace("../imageslamb/", "../images/lamb/")
content = content.replace("../imagescooked/", "../images/cooked/")
content = content.replace("../imagessauce/", "../images/sauce/")

with open('H:\\选品网站\\达生源网站\\retail\\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("retail/index.html 路径修复完成")
