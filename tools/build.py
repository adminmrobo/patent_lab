# -*- coding: utf-8 -*-
"""python3 tools/build.py [01 02 ...] → 각 폴더의 index.html 생성"""
import sys, os, importlib
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,'pages'))
import lab
which=sys.argv[1:] or ['01','02','03','04','05','06']
for n in which:
    try: m=importlib.import_module('p'+n)
    except ModuleNotFoundError: print('skip',n); continue
    out=os.path.join(HERE,'..',m.PG,'index.html')
    size=lab.build(m.PAGE,out); print(m.PG, round(size/1024),'KB')
