"""Gera os vídeos e áudios das aulas de um módulo novo.

Uso: python3 build_mod.py data_pt AULAS_PT
"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from build_media import build

mod = importlib.import_module(sys.argv[1])
aulas = getattr(mod, sys.argv[2])
for a in aulas:
    a["tag"] = a["id"]
with ThreadPoolExecutor(5) as ex:
    for t in ex.map(lambda a: build(0, a), aulas):
        print("ok", t, flush=True)
