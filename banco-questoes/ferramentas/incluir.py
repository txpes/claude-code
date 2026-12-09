#!/usr/bin/env python3
"""Inclui um bloco de questões novas no JSON da matéria e equilibra o gabarito.

Uso:
  python3 ferramentas/incluir.py MATERIA LOTE bloco.json
      Lê bloco.json (lista de questões, ou objeto {"textos": [...], "questoes": [...]}
      para Português), numera os ids em sequência, completa os campos padrão e grava
      em questoes/objetivas/MATERIA.json. Não grava se houver problema de forma.

  python3 ferramentas/incluir.py MATERIA LOTE --balancear
      Troca a posição da alternativa correta, só nos formatos em que a ordem das
      alternativas é livre (correta, incorreta, caso, grafico, lacunas), até que
      cada letra fique com n/5 ± 1 questões da matéria no lote.

Campos padrão: materia, prioridade "A", afirmativas [], base_legal [], tema_atual false,
fonte "inedita", lote, conferido true. Alternativas podem vir como lista de cinco textos.
Comentários e distratores não devem citar letras, para que a troca de posição seja segura.
"""
import json
import pathlib
import random
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
OBJ = RAIZ / "questoes" / "objetivas"
PREFIXO = {"macro": "MAC", "micro": "MIC", "setor-publico": "SPU", "financas": "FIN", "estatistica": "EST",
           "cosif": "COS", "direito": "DIR", "portugues": "POR", "rlm": "RLM"}
LIVRES = {"correta", "incorreta", "caso", "grafico", "lacunas"}
LETRAS = "ABCDE"
CITA_LETRA = re.compile(r"\b(?i:alternativa|letra|op[cç][aã]o)\s+\(?[A-E]\)?(?![A-Za-zà-ú])")


def ler(materia):
    arq = OBJ / f"{materia}.json"
    if not arq.exists():
        return arq, ({"textos": [], "questoes": []} if materia == "portugues" else [])
    return arq, json.loads(arq.read_text(encoding="utf-8"))


def gravar(arq, conteudo):
    arq.write_text(json.dumps(conteudo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def lista_de(conteudo):
    return conteudo["questoes"] if isinstance(conteudo, dict) else conteudo


def checar_forma(q, rotulo):
    problemas = []
    for letra, texto in q["alternativas"].items():
        if not str(texto).rstrip().endswith("."):
            problemas.append(f"{rotulo}: alternativa {letra} sem ponto final")
    textos = [q["comentario"]] + list(q["distratores"].values())
    if any(CITA_LETRA.search(t) for t in textos):
        problemas.append(f"{rotulo}: comentário ou distrator cita letra de alternativa")
    if q["formato"] != "calculo":
        tam = {k: len(str(v)) for k, v in q["alternativas"].items()}
        maior_errada = max(v for k, v in tam.items() if k != q["gabarito"])
        if tam[q["gabarito"]] > 1.3 * maior_errada:
            problemas.append(f"{rotulo}: alternativa correta muito mais longa que as demais (pista)")
    if re.search(r"\brecentemente\b", q["enunciado"], re.I):
        problemas.append(f"{rotulo}: fato sem data ('recentemente')")
    if q.get("tema_atual") and not q.get("data_corte"):
        q["data_corte"] = "2026-12"
    return problemas


def incluir(materia, lote, caminho):
    novo = json.loads(pathlib.Path(caminho).read_text(encoding="utf-8"))
    textos_novos = novo.get("textos", []) if isinstance(novo, dict) else []
    questoes = novo["questoes"] if isinstance(novo, dict) else novo
    arq, conteudo = ler(materia)
    existentes = lista_de(conteudo)
    numeros = [int(q["id"].split("-")[1]) for q in existentes]
    prox = max(numeros, default=0) + 1
    problemas, saida = [], []
    for i, q in enumerate(questoes):
        if isinstance(q["alternativas"], list):
            if len(q["alternativas"]) != 5:
                problemas.append(f"item {i + 1}: precisa de 5 alternativas")
                continue
            q["alternativas"] = dict(zip(LETRAS, q["alternativas"]))
        qid = f"{PREFIXO[materia]}-{prox:04d}"
        prox += 1
        base = {"id": qid, "materia": materia, "topico": q.pop("topico"), "prioridade": q.pop("prioridade", "A"),
                "formato": q.pop("formato"), "dificuldade": q.pop("dificuldade")}
        if "texto_base_id" in q:
            base["texto_base_id"] = q.pop("texto_base_id")
        if "tabela" in q:
            base["tabela"] = q.pop("tabela")
        base.update(enunciado=q.pop("enunciado"), afirmativas=q.pop("afirmativas", []),
                    alternativas=q.pop("alternativas"), gabarito=q.pop("gabarito"),
                    comentario=q.pop("comentario"), distratores=q.pop("distratores"))
        if "verificacao" in q:
            base["verificacao"] = q.pop("verificacao")
        base.update(base_legal=q.pop("base_legal", []), tema_atual=q.pop("tema_atual", False))
        if base["tema_atual"] or "data_corte" in q:
            base["data_corte"] = q.pop("data_corte", "2026-12")
        base.update(fonte=q.pop("fonte", "inedita"), lote=lote, conferido=q.pop("conferido", True))
        if q:
            problemas.append(f"{qid}: campos desconhecidos {sorted(q)}")
        problemas += checar_forma(base, qid)
        saida.append(base)
    if problemas:
        print("\n".join(problemas))
        print("Nada foi gravado.")
        sys.exit(1)
    existentes.extend(saida)
    if isinstance(conteudo, dict):
        conteudo["textos"].extend(textos_novos)
    gravar(arq, conteudo)
    print(f"{len(saida)} questão(ões) incluída(s) em {arq.name}: {saida[0]['id']} a {saida[-1]['id']}")


def trocar(q, nova):
    velha = q["gabarito"]
    if nova == velha:
        return
    alts, dist = q["alternativas"], q["distratores"]
    alts[velha], alts[nova] = alts[nova], alts[velha]
    dist[velha] = dist.pop(nova)
    q["gabarito"] = nova
    q["alternativas"] = {k: alts[k] for k in LETRAS}
    q["distratores"] = {k: dist[k] for k in sorted(dist)}


def balancear(materia, lote):
    arq, conteudo = ler(materia)
    qs = [q for q in lista_de(conteudo) if q["lote"] == lote]
    n = len(qs)
    alvo_max = -(-n // 5)
    rnd = random.Random(f"{materia}-{lote}")
    for _ in range(10 * n):
        cont = {letra: sum(q["gabarito"] == letra for q in qs) for letra in LETRAS}
        cheia = max(LETRAS, key=lambda x: cont[x])
        vazia = min(LETRAS, key=lambda x: cont[x])
        if cont[cheia] <= alvo_max and cont[vazia] >= n // 5:
            break
        candidatas = [q for q in qs if q["gabarito"] == cheia and q["formato"] in LIVRES]
        if not candidatas:
            print(f"não há questão de formato livre com gabarito {cheia} para trocar")
            break
        trocar(rnd.choice(candidatas), vazia)
    gravar(arq, conteudo)
    cont = {letra: sum(q["gabarito"] == letra for q in qs) for letra in LETRAS}
    print(f"{materia}, lote {lote}: " + ", ".join(f"{k} {v}" for k, v in cont.items()))


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in PREFIXO:
        print(__doc__)
        sys.exit(1)
    if sys.argv[3] == "--balancear":
        balancear(sys.argv[1], int(sys.argv[2]))
    else:
        incluir(sys.argv[1], int(sys.argv[2]), sys.argv[3])
