#!/usr/bin/env python3
"""Testa app/treino.html no navegador (seção 12.8).

Uso: python3 ferramentas/testar_app.py

Requer: pip install playwright && python -m playwright install chromium
(se o Chromium já estiver instalado em /opt/pw-browsers/chromium, ele é usado).

O teste copia treino.html para uma pasta temporária com um dados.js de teste que
parte do dados.js real e acrescenta cópias sintéticas quando o banco ainda tem
poucas questões (para haver bateria de 3, texto-base de Português e ficha real).
Nada na pasta do projeto é alterado.
"""
import copy
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
APP = RAIZ / "app"
TITULO = "Banco de Questões — Economia e Finanças"
PROIBIDO = re.compile(r"bacen|banco[\s_-]*central|\bbcb\b", re.I)
VIEWPORTS = [(1280, 800), (390, 844)]

falhas = []


def checar(cond, msg):
    print(("  ok   " if cond else "  FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def banco_de_teste():
    bruto = (APP / "dados.js").read_text(encoding="utf-8")
    banco = json.loads(bruto[bruto.index("{"):bruto.rindex("}") + 1].replace("<\\/", "</"))
    # Fixture próprio: só o exemplo do lote 0 e cópias dele, para o teste não depender do banco real.
    objs = banco["objetivas"] = [q for q in banco["objetivas"] if q["lote"] == 0]
    banco["textos"] = []
    base = objs[0]
    n = 0
    while len([q for q in objs if q["materia"] == "financas"]) < 3:
        n += 1
        c = copy.deepcopy(base)
        c["id"] = f"FIN-9{n:03d}"
        c["materia"], c["topico"] = "financas", "renda-fixa/teste"
        objs.append(c)
    if not banco["textos"]:
        banco["textos"].append({"id": "T900", "titulo": "Texto de teste", "texto": "Linha um do texto.\nLinha dois.", "fonte": "autoral"})
        for i in range(2):
            c = copy.deepcopy(base)
            c.update(id=f"POR-9{i:03d}", materia="portugues", topico="interpretacao/teste", texto_base_id="T900",
                     formato="afirmativas", afirmativas=["Primeira.", "Segunda."],
                     enunciado="Analise as afirmativas a seguir.\n\nEstá correto o que se afirma em")
            objs.append(c)
    if not banco["reais"]:
        for i, g in enumerate("ABC", 1):
            banco["reais"].append({"prova": "Prova Teste", "cargo": "Cargo", "turno": "manhã", "tipo": 1, "questao": i,
                                   "link": "https://exemplo.invalid/caderno.pdf", "gabarito": g,
                                   "topico": "financas/renda-fixa", "materia": "financas"})
    return banco


def main():
    if not (APP / "dados.js").exists():
        print("Rode ferramentas/build.py antes.")
        sys.exit(1)
    pasta = pathlib.Path(tempfile.mkdtemp(prefix="teste-app-"))
    shutil.copy(APP / "treino.html", pasta / "treino.html")
    banco = banco_de_teste()
    (pasta / "dados.js").write_text("window.BANCO = " + json.dumps(banco, ensure_ascii=False) + ";\n", encoding="utf-8")
    url = (pasta / "treino.html").as_uri()
    comentario = banco["objetivas"][0]["comentario"]

    with sync_playwright() as p:
        try:
            navegador = p.chromium.launch()
        except Exception:  # noqa: BLE001
            alt = "/opt/pw-browsers/chromium"
            if not os.path.exists(alt):
                raise
            navegador = p.chromium.launch(executable_path=alt)

        for largura, altura in VIEWPORTS:
            print(f"\n== Viewport {largura}x{altura}")
            ctx = navegador.new_context(viewport={"width": largura, "height": altura}, accept_downloads=True)
            pg = ctx.new_page()
            erros = []
            pg.on("console", lambda m: erros.append(m.text) if m.type == "error" else None)
            pg.on("pageerror", lambda e: erros.append(str(e)))
            pg.goto(url)
            pg.wait_for_selector("#nav button")

            # Título neutro
            titulo = pg.title()
            checar(titulo == TITULO, f"<title> neutro: {titulo!r}")
            checar(not PROIBIDO.search(pg.inner_text("header") + pg.inner_text("footer")), "cabeçalho e rodapé sem o nome do órgão")
            checar(pg.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 1"), "sem rolagem horizontal")

            # Bateria de 3 questões
            pg.select_option("#bt-mat", "financas")
            pg.select_option("#bt-qtd", "livre")
            pg.fill("#bt-livre", "3")
            pg.click("#bt-iniciar")
            pg.wait_for_selector(".grade-nav")
            checar(pg.locator(".grade-nav button").count() == 3, "bateria com 3 questões")
            sem_gabarito = True
            for i in range(3):
                texto = pg.inner_text("#conteudo")
                if pg.locator(".alt.gab, .alt.errada, .comentario").count() or comentario in texto or re.search(r"\bgabarito\b", texto, re.I) and "O gabarito aparece só no fim" not in texto:
                    sem_gabarito = False
                pg.click(f".alt[data-l='{'ABC'[i]}']")
                checar(pg.locator(".alt.sel").count() == 1, f"questão {i + 1}: resposta marcada sem indicar certo ou errado")
                if pg.locator(".alt.gab, .alt.errada").count():
                    sem_gabarito = False
                if i < 2:
                    pg.click("#prox")
            checar(sem_gabarito, "nenhum gabarito ou comentário visível durante a bateria")
            pg.click("#finalizar")
            pg.wait_for_selector(".correcao")
            checar("Resultado" in pg.inner_text("#conteudo"), "tela de resultado exibida")
            checar(pg.locator(".correcao").count() == 3, "correção das 3 questões")
            checar(pg.locator(".correcao .alt.gab").count() == 3, "gabarito exibido no fim")
            checar(pg.locator(".causas").count() == 2, "causa de erro disponível nas 2 erradas")
            pg.locator(".causas").first.locator("button[data-c='conta']").click()
            pg.click("#nova")

            # Bateria em andamento é retomada após recarregar
            pg.select_option("#bt-qtd", "livre")
            pg.fill("#bt-livre", "3")
            pg.click("#bt-iniciar")
            pg.click(".alt[data-l='B']")
            pg.reload()
            pg.wait_for_selector(".grade-nav")
            checar(pg.locator(".alt.sel[data-l='B']").count() == 1, "bateria em andamento retomada após recarregar")
            pg.keyboard.press("ArrowRight")
            pg.keyboard.press("c")
            checar(pg.locator(".alt.sel[data-l='C']").count() == 1, "atalhos de teclado (seta e letra)")
            pg.click("#finalizar")
            pg.click("#finalizar-mesmo")
            pg.wait_for_selector(".correcao")
            pg.click("#nova")

            # Texto-base de Português
            pg.select_option("#bt-mat", "portugues")
            pg.select_option("#bt-qtd", "livre")
            pg.fill("#bt-livre", "2")
            pg.click("#bt-iniciar")
            checar(pg.locator(".texto-base").count() == 1 and pg.locator("ol.afirm li").count() == 2, "texto-base e afirmativas exibidos")
            pg.click("#finalizar")
            pg.click("#finalizar-mesmo")
            pg.click("#nova")

            # Discursiva D01
            pg.click("#nav button[data-aba='discursiva']")
            pg.click("[data-fazer='D01']")
            pg.wait_for_selector("#d-texto")
            checar(pg.locator(".item-espelho").count() == 0 and "Resposta-modelo" not in pg.inner_text("#conteudo"), "espelho oculto antes do envio")
            pg.fill("#d-texto", "x" * 150 + "\n" + "y" * 10)
            checar(pg.inner_text("#d-linhas").strip() == "4 / 30 linhas", f"contador de linhas: {pg.inner_text('#d-linhas')!r} (esperado 4 / 30)")
            pg.click("#d-enviar")
            pg.wait_for_selector(".item-espelho")
            checar(pg.locator(".item-espelho").count() == 6, "espelho com 6 itens após o envio")
            pg.click("[data-item='a1'][data-f='1']")
            pg.click("[data-mais='b']")
            pg.click("[data-mais='b']")
            pg.fill("#d-erros", "2")
            checar(pg.inner_text("#d-nota").startswith("5,50"), f"nota calculada: {pg.inner_text('#d-nota')!r} (esperado 5,50)")
            pg.click("#d-salvar")
            checar("salva" in pg.inner_text("#d-salvo"), "tentativa da discursiva salva")
            pg.click("#d-lista")

            # Simulado (só questões conferidas)
            pg.click("#nav button[data-aba='simulado']")
            pg.click("#sim-iniciar")
            pg.wait_for_selector(".grade-nav")
            pg.click("#finalizar")
            pg.click("#finalizar-mesmo")
            pg.wait_for_selector(".correcao")
            checar("Por bloco" in pg.inner_text("#conteudo"), "resultado do simulado por bloco")
            pg.click("#nova")

            # Revisão: erros entram na caixa 1
            pg.click("#nav button[data-aba='revisao']")
            checar("Revisão espaçada" in pg.inner_text("#conteudo"), "aba de revisão abre")

            # Provas reais: gabarito só depois de corrigir
            pg.click("#nav button[data-aba='reais']")
            pg.click("[data-prova]")
            checar(pg.locator(".selo.ok, .selo.erro").count() == 0, "folha de prova real sem gabarito antes de corrigir")
            pg.click(".folha button[data-q='1'][data-l='A']")
            pg.click("#f-corrigir")
            pg.click("#f-mesmo")
            checar("resultado" in pg.inner_text("#conteudo"), "prova real corrigida com nota por matéria")
            pg.click("#f-voltar")

            # Painel e exportação
            pg.click("#nav button[data-aba='painel']")
            checar("Acerto por matéria" in pg.inner_text("#conteudo"), "painel abre com acerto por matéria")
            with pg.expect_download() as dl:
                pg.click("#exportar")
            arq = dl.value
            checar(re.fullmatch(r"progresso-\d{4}-\d{2}-\d{2}\.json", arq.suggested_filename) is not None, f"nome do arquivo exportado: {arq.suggested_filename}")
            dados = json.loads(pathlib.Path(arq.path()).read_text(encoding="utf-8"))
            checar(len(dados["dados"]["bt.q.respostas"]) >= 3 and "D01" in dados["dados"]["bt.d.tentativas"], "exportação contém respostas e discursivas")

            # Importação do mesmo arquivo
            pg.set_input_files("#importar", arq.path())
            pg.wait_for_function("document.querySelector('#imp-msg') && document.querySelector('#imp-msg').textContent.length > 0")
            checar("importado" in pg.inner_text("#imp-msg"), "importação de progresso")

            # Caderno: questões primeiro, gabarito no fim
            pg.click("#nav button[data-aba='imprimir']")
            pg.click("#im-gerar")
            cad = pg.inner_text("#caderno")
            ultima_q = max(m.start() for m in re.finditer(r"Questão \d+", cad))
            checar(cad.index("Gabarito comentado") > ultima_q, "caderno com gabarito depois de todas as questões")
            checar(not PROIBIDO.search(cad.split("Questão 1")[0]), "cabeçalho do caderno neutro")
            pg.click("#cad-voltar")

            checar(not erros, "console sem erros" + (f": {erros}" if erros else ""))
            ctx.close()
        navegador.close()
    shutil.rmtree(pasta, ignore_errors=True)
    print("\n" + ("TODOS OS TESTES PASSARAM" if not falhas else f"{len(falhas)} falha(s)"))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
