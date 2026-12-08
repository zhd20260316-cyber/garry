# -*- coding: utf-8 -*-
"""下载 Class 9 作业所需的个股月度数据（课程公开仓库，约 75 MB）

用法：python fetch_cross_section.py
"""
import os
import urllib.request

URL = ('https://gitee.com/beta-alpha/python-and-data-analysis/raw/master/'
       'datasets/cross_section2023.csv')
OUT = os.path.join('datasets', 'cross_section2023.csv')

os.makedirs('datasets', exist_ok=True)
if os.path.exists(OUT):
    print('已存在:', OUT)
else:
    print('下载中（约 75 MB）:', URL)
    urllib.request.urlretrieve(URL, OUT)
    print('已保存:', OUT, os.path.getsize(OUT), 'bytes')
