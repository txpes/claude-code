# Registro de lotes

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
