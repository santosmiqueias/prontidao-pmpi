import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor
from build_media import build
from data2 import NOVAS
for a in NOVAS: a["tag"] = a["id"]
with ThreadPoolExecutor(5) as ex:
    for t in ex.map(lambda a: build(0, a), NOVAS): print("ok", t)
