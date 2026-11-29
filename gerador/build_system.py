import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import AULAS
from data2 import NOVAS, Q
from data3 import R
from data_pt import AULAS_PT
from data_rlm import AULAS_RLM
from data_info import AULAS_INFO
from data_cg import AULAS_CG
from leis import nomear
from mapas_extra import EXTRA as MAPA_EXTRA
from fcc_esp import FCC_ESP
from fcc_bas import FCC_BAS
import random, re, hashlib
from fcc_extra_esp import EXTRA_ESP
from fcc_extra_bas import EXTRA_BAS
FCC = {**FCC_ESP, **FCC_BAS}
for _k, _v in {**EXTRA_ESP, **EXTRA_BAS}.items():
    FCC[_k] = dict(FCC[_k], q=FCC[_k]["q"] + _v)
ESPECIFICOS = {"pm", "cf", "penal", "especial", "adm"}

def _ordenada(alts):
    if all(re.match(r"^(I|II|III|IV|V)[ ,e]", x) for x in alts):
        return True
    nums = []
    for x in alts:
        m = re.match(r"^[^0-9]*([0-9][0-9.,]*)", x)
        if not m:
            return False
        nums.append(float(m.group(1).replace(".", "").replace(",", ".") or 0))
    return nums == sorted(nums) or nums == sorted(nums, reverse=True)

def fcc_questoes(aid):
    out = []
    for q in FCC[aid]["q"]:
        alts, c = list(q["alts"]), q["c"]
        if not _ordenada(alts):
            rnd = random.Random(int(hashlib.md5(q["t"].encode()).hexdigest(), 16))
            ordem = list(range(5)); rnd.shuffle(ordem)
            alts = [q["alts"][i] for i in ordem]; c = ordem.index(q["c"])
        out.append(dict(t=q["t"], alts=alts, c=c, r=q["r"], a=[list(x) for x in q.get("a", [])]))
    return out
EXTRA = AULAS_PT + AULAS_RLM + AULAS_INFO + AULAS_CG
ROOT = os.path.dirname(os.path.abspath(__file__))

MODULOS = [
 ("pm", "Legislação da PM", "Federal e estadual: o coração da prova específica",
  ["ce-pi", "lei-3529", "estatuto-1", "estatuto-2", "cedme", "promocao", "pm-federal"]),
 ("cf", "Constituição Federal", "Princípios, direitos, Estado e segurança pública",
  ["cf-principios", "cf-direitos", "cf-estado", "cf-seguranca"]),
 ("penal", "Direito Penal", "Lei penal, teoria do crime, penas e crimes em espécie",
  ["penal-lei", "penal-crime", "penal-concurso", "penal-especie"]),
 ("especial", "Legislação Especial e Direitos Humanos", "Leis penais especiais e tratados internacionais",
  ["leg-especial", "leg-abuso", "tratados"]),
 ("adm", "Direito Administrativo", "Organização, poderes, controle e improbidade", ["adm"]),
 ("piaui", "Conhecimentos Regionais do Piauí", "História, natureza, sociedade e meio ambiente",
  ["pi-historia", "pi-natureza", "pi-sociedade", "pi-ambiente"]),
 ("pt", "Língua Portuguesa", "Interpretação, gramática, concordância, regência, crase e pontuação",
  ["pt-interpretacao", "pt-linguagem", "pt-figuras", "pt-acentuacao", "pt-morfologia", "pt-sintaxe",
   "pt-concordancia", "pt-regencia", "pt-crase", "pt-pontuacao"]),
 ("rlm", "Raciocínio Lógico e Matemática", "Lógica, conjuntos, porcentagem, geometria, funções e probabilidade",
  [a["id"] for a in AULAS_RLM]),
 ("info", "Noções de Informática", "Hardware, Windows 10, Word, Excel, PowerPoint e internet",
  [a["id"] for a in AULAS_INFO]),
 ("cg", "Conhecimentos Gerais", "Geopolítica, blocos, conflitos, Brasil e meio ambiente",
  [a["id"] for a in AULAS_CG]),
]

aulas = {}
for n, a in enumerate(AULAS, 1):
    aulas[a["id"]] = dict(a, video=f"videos/{n:02d}-{a['id']}.mp4")
for a in NOVAS + EXTRA:
    aulas[a["id"]] = dict(a, video=f"videos/{a['id']}.mp4")
out = []
for mid, nome, desc, ids in MODULOS:
    for i in ids:
        a = aulas[i]
        out.append(dict(id=i, modulo=mid, titulo=a["titulo"], area=a["area"], base=a["base"], video=a["video"],
                        resumo=a["resumo"], pegadinhas=a["pegadinhas"], mapa=[[k, v] for k, v in a["mapa"].items()],
                        roteiro=" ".join(s[2] for s in a["slides"]),
                        fcc=FCC[i]["fcc"], especifico=(mid in ESPECIFICOS), questoes=fcc_questoes(i),
                        revisao=([dict(t=t, c=c, r=r, a=[list(x) for x in arts]) for t, c, r, arts in a["q"]] if "q" in a else
                                 [dict(t=t, c=c, r=R[i][k][0], a=[list(x) for x in R[i][k][1]]) for k, (t, c, e) in enumerate(Q.get(i, []))])))
assert len(out) == len(aulas), (len(out), len(aulas))
# nome da lei ao lado do número (não altera títulos, roteiro nem o texto literal dos artigos)
def _mesclar_mapa(mapa, extras):
    mapa = [[k, list(v)] for k, v in mapa]
    for ramo, itens in extras:
        alvo = next((m for m in mapa if m[0] == ramo), None)
        if alvo is None:
            mapa.append([ramo, list(itens)])
        else:
            alvo[1] += [i for i in itens if i not in alvo[1]]
    return mapa

for x in out:
    x["mapa"] = _mesclar_mapa(x["mapa"], MAPA_EXTRA.get(x["id"], []))
    x["base"] = nomear(x["base"])
    x["resumo"] = [nomear(t) for t in x["resumo"]]
    x["pegadinhas"] = [nomear(t) for t in x["pegadinhas"]]
    x["mapa"] = [[nomear(k), [nomear(f) for f in v]] for k, v in x["mapa"]]
    x["fcc"] = nomear(x["fcc"])
    for q in x["revisao"]:
        q["t"], q["r"] = nomear(q["t"]), nomear(q["r"])
        q["a"] = [[nomear(ref), txt] for ref, txt in q["a"]]
    for q in x["questoes"]:
        q["t"], q["r"] = nomear(q["t"]), nomear(q["r"])
        q["alts"] = [nomear(t) for t in q["alts"]]
        q["a"] = [[nomear(ref), txt] for ref, txt in q["a"]]
mods = [dict(id=m, nome=n, desc=d, aulas=ids) for m, n, d, ids in MODULOS]
DATA = json.dumps(dict(modulos=mods, aulas=out), ensure_ascii=False).replace("<", "\\u003c")
nq = sum(len(a["questoes"]) for a in out)

page = open(os.path.join(ROOT, "sistema_template.html"), encoding="utf-8").read()
page = page.replace("/*__DATA__*/null", DATA).replace("__NAULAS__", str(len(out))).replace("__NQ__", str(nq))
open(os.path.join(ROOT, "sistema-pmpi.html"), "w", encoding="utf-8").write(page)
# versão independente (GitHub Pages): documento completo na raiz do repositório
head = '<!doctype html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n</head>\n<body style="margin:0">\n'
open(os.path.join(ROOT, "..", "index.html"), "w", encoding="utf-8").write(head + page + "\n</body>\n</html>\n")
print("ok", len(out), "aulas", nq, "questões", len(page)//1024, "KB")
