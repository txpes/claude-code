#!/usr/bin/env python3
"""Gera app/dados.js a partir de questoes/.

Uso: python3 ferramentas/build.py

Roda o validador (com verificação de cálculos) antes e recusa gerar se houver erro.
"""
import collections
import datetime
import json
import pathlib
import subprocess
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
QUESTOES = RAIZ / "questoes"
SAIDA = RAIZ / "app" / "dados.js"


def ler(caminho):
    return json.loads(caminho.read_text(encoding="utf-8"))


def main():
    r = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "validar.py"), "--calc"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout)
        print(r.stderr, file=sys.stderr)
        print("build.py: o validador acusou erro; dados.js não foi gerado.", file=sys.stderr)
        sys.exit(1)

    config = ler(QUESTOES / "config.json")
    textos, objetivas = [], []
    for arquivo in sorted((QUESTOES / "objetivas").glob("*.json")):
        conteudo = ler(arquivo)
        if isinstance(conteudo, dict):
            textos.extend(conteudo.get("textos", []))
            objetivas.extend(conteudo.get("questoes", []))
        else:
            objetivas.extend(conteudo)
    discursivas = [ler(a) for a in sorted((QUESTOES / "discursivas").glob("*.json"))]
    discursivas.sort(key=lambda d: (d["id"][0], int("".join(c for c in d["id"] if c.isdigit()) or 0)))
    reais_arq = QUESTOES / "reais.json"
    reais = ler(reais_arq) if reais_arq.exists() else []

    banco = {
        "gerado_em": datetime.datetime.now().isoformat(timespec="seconds"),
        "versao": config.get("versao", 1),
        "config": config,
        "textos": textos,
        "objetivas": objetivas,
        "discursivas": discursivas,
        "reais": reais,
    }
    corpo = json.dumps(banco, ensure_ascii=False, separators=(",", ":"))
    # Evita que um "</script>" dentro de algum texto feche a tag do HTML.
    corpo = corpo.replace("</", "<\\/")
    SAIDA.write_text("window.BANCO = " + corpo + ";\n", encoding="utf-8")

    por_materia = collections.Counter(q["materia"] for q in objetivas)
    print(f"dados.js gerado em {SAIDA.relative_to(RAIZ)}")
    print(f"Objetivas: {len(objetivas)} | Textos-base: {len(textos)} | "
          f"Discursivas: {len(discursivas)} | Fichas reais: {len(reais)}")
    for materia, n in sorted(por_materia.items()):
        print(f"  {materia}: {n}")


if __name__ == "__main__":
    main()
