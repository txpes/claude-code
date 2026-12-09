# Registro de mudanças

## Lote 0 — 2026-12-09
- Estrutura criada; `validar.py` igual ao da seção 11, sem alterações.
- `config.json` com os valores padrão da seção 12.6 (versão 1).
- Exemplos FIN-0001 e D01 gravados com `lote: 0`.
- `build.py` e `app/treino.html` criados; testes do aplicativo aprovados.

## Lote 1 — 2026-12-09
- 400 objetivas inéditas, só de tópicos de prioridade A: Finanças 72, Macro 64, Estatística 52, COSIF 46, Direito 52, Micro 38, Setor Público 26, Português 30 (10 textos autorais), RLM 20.
- Discursivas D02 a D08 (D03 e D06 de cálculo, com verificação).
- Distribuições do lote: gabarito A 20,0%, B 20,2%, C 20,5%, D 20,0%, E 19,2%; maior formato `calculo` com 24%; dificuldade 29,8% / 49,5% / 20,8%; 135 questões com verificação de cálculo; 22 de tema atual.
- Revisão independente por amostra em todas as matérias e em duas discursivas; correções registradas no `PROGRESSO.md`.
- 13 questões de licitações (DIR-0027 a DIR-0039) com `conferido: false`: a Lei 14.133/2021 só foi conferida no texto original.
- `ferramentas/incluir.py` criado para gravar blocos com numeração e checagens de forma.
- `ferramentas/testar_app.py` passou a usar fixture próprio (exemplo do lote 0 e cópias), sem depender do banco real.
- `validar.py --calc --estrito`: zero erros. Formato dos JSON e `config.json` sem mudança (versão 1).

## Etapa 5 — 2026-12-09
- `reais.json` com 565 fichas (só metadados e link do caderno oficial): CVM 2024 Analista Perfil 4 (manhã 40, tarde 70; vale também para Inspetor Perfis 1 e 2, com caderno idêntico), CVM 2024 Perfil 7 tarde (Estatística, 15), Receita Federal 2022 Auditor-Fiscal (manhã 80, tarde 60), Senado 2022 Consultor Legislativo em três especialidades (100 cada).
- Gabaritos definitivos registrados em `config.json` (`provas_reais`).
- Questões fora do mapa usam `materia: "outras"`; o aplicativo ganhou o rótulo “Outras disciplinas”.
- `ferramentas/testar_app.py` passou a usar fixture próprio (só o lote 0), para não depender do banco real.
