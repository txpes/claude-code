#!/usr/bin/env python3
"""Valida o banco de questões.

Uso:
  python3 ferramentas/validar.py             estrutura, campos e regras
  python3 ferramentas/validar.py --calc      também executa as verificações de cálculo
  python3 ferramentas/validar.py --estrito   distribuições por lote viram erro (usar ao fechar um lote)
"""
import collections
import json
import pathlib
import re
import subprocess
import sys
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent.parent
QUESTOES = RAIZ / "questoes"
ESTRITO = "--estrito" in sys.argv
CALC = "--calc" in sys.argv
PROIBIDO = re.compile(r"bacen|banco[\s_-]*central|\bbcb\b", re.I)
MATERIAS = {
    "MAC": "macro", "MIC": "micro", "SPU": "setor-publico", "FIN": "financas",
    "EST": "estatistica", "COS": "cosif", "DIR": "direito", "POR": "portugues", "RLM": "rlm",
}
FORMATOS = {"correta", "incorreta", "afirmativas", "vf", "colunas", "caso", "calculo", "grafico", "lacunas"}
FORMATOS_DISC = {"subitens", "caso", "grafico", "calculo", "redacao"}
CAMPOS_OBJ = ["id", "materia", "topico", "prioridade", "formato", "dificuldade", "enunciado",
              "afirmativas", "alternativas", "gabarito", "comentario", "distratores", "base_legal",
              "tema_atual", "fonte", "lote", "conferido"]
CAMPOS_DISC = ["id", "materia", "formato", "enunciado", "linhas_max", "pontos", "espelho",
               "resposta_modelo", "erros_comuns", "tema_atual", "fonte", "lote", "conferido"]
VETADAS = ("todas as anteriores", "nenhuma das anteriores", "todas as alternativas",
           "nenhuma das alternativas")

erros, avisos = [], []


def norm(texto):
    texto = unicodedata.normalize("NFKD", str(texto)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", texto).strip()


def carregar(caminho):
    try:
        return json.loads(caminho.read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        erros.append(f"{caminho.relative_to(RAIZ)}: JSON inválido ({exc})")
        return None


def data_corte_ok(item):
    return bool(re.fullmatch(r"\d{4}-\d{2}", str(item.get("data_corte", ""))))


# 1. Nomes de arquivo e título neutros
for caminho in RAIZ.rglob("*"):
    if ".git" in caminho.parts or caminho.name == "CLAUDE.md":
        continue
    if PROIBIDO.search(caminho.name):
        erros.append(f"nome de arquivo ou pasta proibido: {caminho.relative_to(RAIZ)}")
app = RAIZ / "app" / "treino.html"
if app.exists():
    html = app.read_text(encoding="utf-8")
    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    if titulo and PROIBIDO.search(titulo.group(1)):
        erros.append("app/treino.html: o <title> cita o órgão")

# 2. Objetivas
ids = set()
objetivas = []
por_lote = collections.defaultdict(list)
for arquivo in sorted((QUESTOES / "objetivas").glob("*.json")):
    conteudo = carregar(arquivo)
    if conteudo is None:
        continue
    textos = set()
    if isinstance(conteudo, dict):
        textos = {t.get("id") for t in conteudo.get("textos", [])}
        lista = conteudo.get("questoes", [])
    else:
        lista = conteudo
    for q in lista:
        qid = q.get("id", "?")
        faltam = [c for c in CAMPOS_OBJ if c not in q]
        if faltam:
            erros.append(f"{qid}: faltam campos {faltam}")
            continue
        objetivas.append(q)
        if qid in ids:
            erros.append(f"{qid}: id repetido")
        ids.add(qid)
        if not re.fullmatch(r"[A-Z]{3}-\d{4}", qid):
            erros.append(f"{qid}: id fora do padrão AAA-0000")
        if MATERIAS.get(qid.split("-")[0]) != q["materia"]:
            erros.append(f"{qid}: prefixo do id não corresponde à matéria")
        if arquivo.stem != q["materia"]:
            erros.append(f"{qid}: está em {arquivo.name}, deveria estar em {q['materia']}.json")
        if q["prioridade"] not in ("A", "B", "C"):
            erros.append(f"{qid}: prioridade inválida")
        if q["formato"] not in FORMATOS:
            erros.append(f"{qid}: formato inválido")
        if q["dificuldade"] not in (1, 2, 3):
            erros.append(f"{qid}: dificuldade deve ser 1, 2 ou 3")
        if q.get("texto_base_id") and q["texto_base_id"] not in textos:
            erros.append(f"{qid}: texto_base_id sem texto correspondente")
        alts = q["alternativas"]
        if not isinstance(alts, dict) or sorted(alts) != list("ABCDE") or not all(str(v).strip() for v in alts.values()):
            erros.append(f"{qid}: precisa de cinco alternativas A a E preenchidas")
            continue
        if len({norm(v) for v in alts.values()}) < 5:
            erros.append(f"{qid}: alternativas repetidas")
        if any(v in norm(" ".join(map(str, alts.values()))) for v in VETADAS):
            erros.append(f"{qid}: alternativa do tipo todas ou nenhuma das anteriores")
        if q["gabarito"] not in alts:
            erros.append(f"{qid}: gabarito fora de A a E")
        erradas = sorted(set("ABCDE") - {q["gabarito"]})
        dist = q["distratores"]
        if not isinstance(dist, dict) or sorted(dist) != erradas or not all(str(dist[k]).strip() for k in erradas):
            erros.append(f"{qid}: distratores devem explicar exatamente as quatro letras erradas")
        if q["formato"] in ("afirmativas", "vf", "colunas") and not q["afirmativas"]:
            erros.append(f"{qid}: formato {q['formato']} exige afirmativas")
        if q["formato"] == "calculo" and not q.get("verificacao"):
            erros.append(f"{qid}: questão de cálculo sem verificacao")
        if q["tema_atual"] and not data_corte_ok(q):
            erros.append(f"{qid}: tema atual sem data_corte AAAA-MM")
        if re.search(r"\bgabarito\b|resposta correta e", norm(q["enunciado"])):
            erros.append(f"{qid}: o enunciado parece revelar a resposta")
        if not str(q["comentario"]).strip():
            erros.append(f"{qid}: comentário vazio")
        tamanhos = [len(str(v)) for v in alts.values()]
        if q["formato"] != "calculo" and max(tamanhos) > 60 and max(tamanhos) > 3 * min(tamanhos):
            avisos.append(f"{qid}: alternativas com tamanhos muito diferentes")
        por_lote[q["lote"]].append(q)

# 3. Distribuições por lote
destino = erros if ESTRITO else avisos
for lote, qs in sorted(por_lote.items()):
    n = len(qs)
    if lote == 0 or n < 50:
        continue
    letras = collections.Counter(q["gabarito"] for q in qs)
    for letra in "ABCDE":
        fatia = letras[letra] / n
        if not 0.18 <= fatia <= 0.22:
            destino.append(f"lote {lote}: letra {letra} em {fatia:.0%} do gabarito (faixa de 18% a 22%)")
    for formato, c in collections.Counter(q["formato"] for q in qs).items():
        if c / n > 0.35:
            destino.append(f"lote {lote}: formato {formato} em {c / n:.0%} (máximo 35%)")
    dificuldade = collections.Counter(q["dificuldade"] for q in qs)
    for nivel, alvo in {1: 0.30, 2: 0.50, 3: 0.20}.items():
        if abs(dificuldade[nivel] / n - alvo) > 0.08:
            avisos.append(f"lote {lote}: dificuldade {nivel} em {dificuldade[nivel] / n:.0%} (alvo {alvo:.0%})")

# 4. Discursivas
discursivas = []
for arquivo in sorted((QUESTOES / "discursivas").glob("*.json")):
    d = carregar(arquivo)
    if d is None:
        continue
    if not isinstance(d, dict):
        erros.append(f"{arquivo.name}: deve conter um objeto")
        continue
    did = d.get("id", arquivo.stem)
    faltam = [c for c in CAMPOS_DISC if c not in d]
    if faltam:
        erros.append(f"{did}: faltam campos {faltam}")
        continue
    discursivas.append(d)
    if arquivo.stem != did:
        erros.append(f"{did}: o arquivo deve se chamar {did}.json")
    if d["formato"] not in FORMATOS_DISC:
        erros.append(f"{did}: formato inválido")
    soma = round(sum(float(i.get("pontos", 0)) for i in d["espelho"]), 2)
    if soma != float(d["pontos"]):
        erros.append(f"{did}: espelho soma {soma}, mas a questão vale {d['pontos']}")
    for item in d["espelho"]:
        if not {"item", "descricao", "pontos", "palavras_chave", "parcial"} <= set(item):
            erros.append(f"{did}: item de espelho incompleto ({item.get('item', '?')})")
        elif item["parcial"] not in ("proporcional", "por_elemento"):
            erros.append(f"{did}: parcial inválido no item {item['item']}")
    palavras = len(str(d["resposta_modelo"]).split())
    if not 180 <= palavras <= 400:
        avisos.append(f"{did}: resposta-modelo com {palavras} palavras (alvo de 250 a 300)")
    if d["formato"] == "calculo" and not d.get("verificacao"):
        erros.append(f"{did}: discursiva de cálculo sem verificacao")
    if d["tema_atual"] and not data_corte_ok(d):
        erros.append(f"{did}: tema atual sem data_corte AAAA-MM")

# 5. Fichas de provas reais
reais_arq = QUESTOES / "reais.json"
reais = carregar(reais_arq) if reais_arq.exists() else []
for ficha in reais or []:
    chave = f"{ficha.get('prova', '?')} {ficha.get('turno', '')} Q{ficha.get('questao', '?')}"
    if not str(ficha.get("link", "")).startswith("https://"):
        erros.append(f"{chave}: link oficial ausente")
    if ficha.get("gabarito") not in [*"ABCDE", "anulada"]:
        erros.append(f"{chave}: gabarito inválido")
    if not ficha.get("topico"):
        avisos.append(f"{chave}: sem tópico do mapa")

# 6. Verificação de cálculos
if CALC:
    for item in objetivas + discursivas:
        codigo = item.get("verificacao")
        if not codigo:
            continue
        try:
            r = subprocess.run([sys.executable, "-I", "-c", codigo], capture_output=True, text=True, timeout=20)
        except subprocess.TimeoutExpired:
            erros.append(f"{item['id']}: verificação de cálculo excedeu o tempo")
            continue
        if r.returncode != 0:
            erros.append(f"{item['id']}: verificação de cálculo falhou: {r.stderr.strip()[-300:]}")

# Resumo
print(f"Objetivas: {len(objetivas)} | Discursivas: {len(discursivas)} | Fichas reais: {len(reais or [])}")
for lote, qs in sorted(por_lote.items()):
    contagem = collections.Counter(q["materia"] for q in qs)
    print(f"  lote {lote}: {len(qs)} -> " + ", ".join(f"{k} {v}" for k, v in sorted(contagem.items())))
nao_conferidas = sum(1 for q in objetivas if not q["conferido"])
if nao_conferidas:
    print(f"  a conferir: {nao_conferidas}")
for aviso in avisos:
    print("AVISO:", aviso)
for erro in erros:
    print("ERRO:", erro)
print("OK" if not erros else f"{len(erros)} erro(s)")
sys.exit(1 if erros else 0)
