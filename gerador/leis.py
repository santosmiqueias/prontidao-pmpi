"""Acrescenta o nome popular das leis citadas só pelo número.

Ex.: "Lei 9.605/1998" -> "Lei 9.605/1998 (Lei de Crimes Ambientais)".
Se o nome (ou um apelido dele) já aparece no mesmo texto, nada muda.
Dentro de parênteses, usa travessão para não aninhar parênteses.
"""
import re

# número -> (nome que será inserido, [apelidos que, se presentes, dispensam o nome])
LEIS = {
 "667":    ("reorganiza as Polícias Militares", ["reorganiza", "Reorganiza"]),
 "88.777": ("R-200", ["R-200"]),
 "19.841": ("Carta das Nações Unidas", ["Carta das Nações Unidas", "Carta da ONU"]),
 "592":    ("Pacto Internacional sobre Direitos Civis e Políticos", ["Pacto Internacional", "Pacto Civil"]),
 "40":     ("Convenção contra a Tortura", ["Convenção contra a Tortura"]),
 "12.422": ("Regulamento de Promoção de Praças", ["Regulamento de Promoção", "Regulamento a Promoção"]),
 "68":     ("Lei de Promoção de Praças", ["Promoção de Praças"]),
 "87":     ("Planejamento Territorial do Piauí", ["Territórios de Desenvolvimento", "Planejamento"]),
 "104":    ("cria as polícias penais", ["polícias penais", "Polícias penais"]),
 "19":     ("Reforma Administrativa", ["Reforma Administrativa"]),
 "11.340": ("Lei Maria da Penha", ["Maria da Penha"]),
 "8.069":  ("Estatuto da Criança e do Adolescente", ["Estatuto da Criança", "ECA"]),
 "9.099":  ("Lei dos Juizados Especiais", ["Juizados"]),
 "12.305": ("Política Nacional de Resíduos Sólidos", ["Resíduos Sólidos"]),
 "12.527": ("Lei de Acesso à Informação", ["Acesso à Informação", "LAI"]),
 "12.651": ("Código Florestal", ["Código Florestal"]),
 "12.850": ("Lei das Organizações Criminosas", ["organização criminosa", "Organizações Criminosas"]),
 "13.869": ("Lei de Abuso de Autoridade", ["Abuso de Autoridade", "abuso de autoridade"]),
 "13.954": ("Proteção Social dos Militares", ["proteção social", "Proteção Social"]),
 "13.964": ("Pacote Anticrime", ["Pacote Anticrime", "pacote anticrime"]),
 "14.132": ("Lei do Stalking", ["Stalking", "stalking"]),
 "14.230": ("Nova Lei de Improbidade", ["Nova Lei de Improbidade"]),
 "14.751": ("Lei Orgânica Nacional das PMs", ["Lei Orgânica"]),
 "14.994": ("Pacote Antifeminicídio", ["Antifeminicídio"]),
 "3.529":  ("Organização Básica da PMPI", ["Organização Básica"]),
 "3.808":  ("Estatuto dos Policiais Militares do Piauí", ["Estatuto"]),
 "5.378":  ("Código de Vencimentos da PMPI", ["Código de Vencimentos"]),
 "6.173":  ("Lei do Subsídio dos Militares", ["subsídio", "Subsídio"]),
 "6.938":  ("Política Nacional do Meio Ambiente", ["Política Nacional do Meio Ambiente"]),
 "7.725":  ("Código de Ética e Disciplina dos Militares do Piauí", ["Código de Ética", "CEDME"]),
 "8.429":  ("Lei de Improbidade Administrativa", ["Improbidade", "improbidade"]),
 "9.605":  ("Lei de Crimes Ambientais", ["Crimes Ambientais", "crimes ambientais"]),
 "9.985":  ("SNUC, Sistema Nacional de Unidades de Conservação", ["SNUC"]),
}

PREF = r"(?:Lei Complementar|Decreto-Lei|Decreto|Lei|LC|EC)(?:\s+(?:Federal|Estadual|federal|estadual))?(?:\s+n[º°]\.?)?\s*"
NUM = "|".join(sorted((re.escape(k) for k in LEIS), key=len, reverse=True))
PAT = re.compile(PREF + r"(" + NUM + r")(?![\d.])(?:/\d{2,4})?")


def _dentro_de_parenteses(s, pos):
    return s.count("(", 0, pos) > s.count(")", 0, pos)


def nomear(s):
    if not isinstance(s, str) or not PAT.search(s):
        return s
    out, last, usados = [], 0, set()
    for m in PAT.finditer(s):
        num = m.group(1)
        nome, apelidos = LEIS[num]
        out.append(s[last:m.end()])
        last = m.end()
        if num in usados or any(a in s for a in apelidos):
            continue
        resto = s[m.end():m.end() + 3]
        if resto.startswith(" ("):  # já tem um parêntese explicativo logo depois
            continue
        usados.add(num)
        out.append(f" – {nome}" if _dentro_de_parenteses(s, m.start()) else f" ({nome})")
    out.append(s[last:])
    return "".join(out)


if __name__ == "__main__":
    for t in ["Lei 9.605/1998.", "Lei 13.869/2019, art. 1º, § 2º", "Promoção (LC 68/2006, Decreto 12.422/2006, Lei 5.378/2004)",
              "Lei de Crimes Ambientais (Lei 9.605/1998)", "art. 40 da CF", "Decreto 40/1991 (Convenção contra a Tortura)"]:
        print(nomear(t))
