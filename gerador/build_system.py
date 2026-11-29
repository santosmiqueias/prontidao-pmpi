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
                        questoes=([dict(t=t, c=c, e=r, r=r, a=[list(x) for x in arts]) for t, c, r, arts in a["q"]] if "q" in a else
                                  [dict(t=t, c=c, e=e, r=R[i][k][0], a=[[ref, txt] for ref, txt in R[i][k][1]]) for k, (t, c, e) in enumerate(Q.get(i, []))])))
assert len(out) == len(aulas), (len(out), len(aulas))
# nome da lei ao lado do número (não altera títulos, roteiro nem o texto literal dos artigos)
for x in out:
    x["base"] = nomear(x["base"])
    x["resumo"] = [nomear(t) for t in x["resumo"]]
    x["pegadinhas"] = [nomear(t) for t in x["pegadinhas"]]
    x["mapa"] = [[nomear(k), [nomear(f) for f in v]] for k, v in x["mapa"]]
    for q in x["questoes"]:
        q["t"], q["e"], q["r"] = nomear(q["t"]), nomear(q["e"]), nomear(q["r"])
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
