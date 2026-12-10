#!/usr/bin/env python3
"""Ordena as alternativas numéricas das questões de cálculo de um lote.

Uso: python3 ferramentas/ordenar.py MATERIA LOTE

Alternativas de cálculo com um único valor numérico ficam em ordem crescente ou
decrescente, para que a correta nunca apareça fora da sequência (pista involuntária).
A ordem de cada questão é escolhida para equilibrar as letras do gabarito na matéria.
"""
import json, pathlib, re, sys, collections
RAIZ = pathlib.Path(__file__).resolve().parent.parent
LETRAS = "ABCDE"
NUM = re.compile(r"[−-]?\s*(?:R\$\s*)?[−-]?\d[\d.]*(?:,\d+)?")

def valor(txt):
    achados = NUM.findall(txt)
    if len(achados) != 1:
        return None
    s = achados[0]
    neg = "−" in s or "-" in s
    s = re.sub(r"[^\d,.]", "", s).replace(".", "").replace(",", ".")
    try:
        v = float(s)
    except ValueError:
        return None
    return -v if neg else v

materia, lote = sys.argv[1], int(sys.argv[2])
arq = RAIZ / "questoes" / "objetivas" / f"{materia}.json"
conteudo = json.loads(arq.read_text(encoding="utf-8"))
lista = conteudo["questoes"] if isinstance(conteudo, dict) else conteudo
qs = [q for q in lista if q["lote"] == lote]
cont = collections.Counter(q["gabarito"] for q in qs if q["formato"] != "calculo")
alvo = []
for q in qs:
    if q["formato"] != "calculo":
        continue
    vals = {k: valor(v) for k, v in q["alternativas"].items()}
    if any(v is None for v in vals.values()) or len(set(vals.values())) < 5:
        cont[q["gabarito"]] += 1
        continue
    alvo.append((q, vals))
for q, vals in alvo:
    opcoes = []
    for rev in (False, True):
        ordem = sorted(LETRAS, key=lambda k: vals[k], reverse=rev)
        opcoes.append((LETRAS[ordem.index(q["gabarito"])], ordem))
    nova, ordem = min(opcoes, key=lambda o: cont[o[0]])
    cont[nova] += 1
    alts, dist = q["alternativas"], q["distratores"]
    q["alternativas"] = {LETRAS[i]: alts[k] for i, k in enumerate(ordem)}
    q["distratores"] = {LETRAS[i]: dist[k] for i, k in enumerate(ordem) if k != q["gabarito"]}
    q["gabarito"] = nova
arq.write_text(json.dumps(conteudo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"{materia} lote {lote}: {len(alvo)} questões de cálculo ordenadas; letras {dict(sorted(cont.items()))}")
