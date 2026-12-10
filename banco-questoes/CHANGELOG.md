# Registro de lotes

## Fichas de provas reais, item 5 — 2026-12-10
- 234 fichas novas, de 565 para 799.
  - TCE-TO 2022, Auditor (Ciências Econômicas): 70.
  - TRT-13 2022, Analista (Estatística): 70.
  - ALEMA 2023, Economista: 60.
  - CGM-RJ 2023, Contador: 20.
  - CGE-SC 2022, Auditor (manhã): 14.
- Só metadados, link do caderno oficial e gabarito definitivo.

## Lote 3 — 2026-12-10
- 600 questões objetivas: Finanças 108, Macro 96, Estatística 78, COSIF 69, Direito 78, Micro 57, Setor Público 39, Português 45 e RLM 30.
- Tópicos: 475 de prioridade A e 125 de prioridade B (79/21). Somando os lotes 2 e 3, são 305 de 1.200 questões B (25%). O motivo está no PROGRESSO.
- Gabarito: A 20,5%, B 20,0%, C 20,5%, D 19,7% e E 19,3%.
- Formatos:
  - `correta` 35,0%
  - `calculo` 30,5%
  - `caso` 15,2%
  - `vf` 5,3%
  - `afirmativas` 5,2%
  - `incorreta` 3,2%
  - `lacunas` 3,2%
  - `colunas` 2,5%
- 201 questões com `verificacao`.
- Dificuldade: nível 1 em 28%, nível 2 em 50% e nível 3 em 21%.
- Conferência: 45 questões novas saem com `conferido: false`. São licitações (a Lei 14.133 só está disponível no texto original), conceitos gerais de COSIF e TVM, fatos de economia brasileira e um item de Macro.
- Português: 9 textos autorais novos (T023 a T031), com 4 a 5 questões cada.
- Discursivas D17 a D32:
  - D17 VaR e expected shortfall (cálculo)
  - D18 liquidez, LCR e NSFR (caso)
  - D19 Basileia III
  - D20 regimes de resolução e FGC
  - D21 criptoativos e Drex
  - D22 risco cibernético e de terceiros (caso)
  - D23 risco climático
  - D24 inteligência artificial
  - D25 saída de regressão (gráfico)
  - D26 logit e perda esperada (cálculo)
  - D27 séries de inflação
  - D28 Resolução 4.966 (caso)
  - D29 controles internos (caso)
  - D30 processo sancionador da Lei 13.506
  - D31 improbidade
  - D32 licitação de TI (caso)
- D21, D22, D23 e D32 têm `conferido: false`.
- `validar.py --calc --estrito` passou sem erros, e `testar_app.py` foi aprovado.

## Lote 2 — 2026-12-10
- 600 questões objetivas: Finanças 108, Macro 96, Estatística 78, COSIF 69, Direito 78, Micro 57, Setor Público 39, Português 45 e RLM 30.
- Tópicos: 420 de prioridade A e 180 de prioridade B (70/30).
- Gabarito: A 19,5%, B 20,5%, C 21,7%, D 20,2% e E 18,2%.
- Formatos:
  - `calculo` 28,8%
  - `correta` 21,2%
  - `caso` 11,5%
  - `vf` 9,0%
  - `incorreta` 8,2%
  - `lacunas` 7,8%
  - `afirmativas` 7,3%
  - `colunas` 6,2%
- 176 questões com `verificacao`.
- Dificuldade: nível 1 em 24%, nível 2 em 58% e nível 3 em 17%. O nível 2 ficou acima do alvo de 50%, e o motivo está registrado no PROGRESSO.
- Conferência: 81 questões saem com `conferido: false`. São fatos históricos de economia brasileira, NBC TA e conceitos gerais de COSIF/TVM, licitações (Lei 14.133 só no texto original) e a PEC 65/2023.
- Português: 12 textos autorais novos (T011 a T022), de 127 a 179 palavras, com 3 ou 4 questões cada.
- Discursivas D09 a D16: reforma tributária; incidência e peso morto (cálculo); seguro de depósitos e risco moral (caso); seleção adversa no crédito; concorrência com Pix e Open Finance; captura regulatória e autonomia; curva de juros; risco de taxa de juros da carteira bancária (cálculo).
- Ferramentas novas:
  - `ferramentas/ordenar.py` ordena as alternativas numéricas de cálculo.
  - Verificação de lacunas com combinação modal, feita fora do validador.
- `validar.py --calc --estrito` passou sem erros, e `testar_app.py` foi aprovado.

## Lote 1 — 2026-12-09
- 400 questões objetivas, só de tópicos A, e discursivas D02 a D08.
- Aplicativo `app/treino.html` e `ferramentas/incluir.py`.
- Etapa 5: 565 fichas de provas reais.
