# Banco de Questões FGV — Economia e Finanças

Instruções completas para o Claude Code montar, validar e manter um banco de questões no padrão FGV, com um aplicativo de treino offline. Este arquivo é a fonte única do projeto: tudo o que você precisa está aqui.

---

## 0. Como usar este arquivo

**Para o usuário (Thomás):**

1. Crie uma pasta vazia (por exemplo, `banco-questoes`) e salve este arquivo nela com o nome `CLAUDE.md`.
2. Abra o Claude Code nessa pasta.
3. Primeira mensagem: `Execute a Etapa 0 e a Etapa 1.`
4. Nas sessões seguintes: `Continue de onde parou.` O Claude Code lê o `PROGRESSO.md` e segue.
5. Quando o edital sair, cole o PDF (ou o link) na pasta e diga: `Saiu o edital. Execute a Etapa E.`

**Para o Claude Code:**

- Trabalhe em português.
- Não faça perguntas sobre pontos que este arquivo não decide: escolha a opção mais razoável, siga e registre a decisão no `PROGRESSO.md`.
- Comece toda sessão lendo `PROGRESSO.md` (se existir) e termine toda sessão atualizando esse arquivo.
- Ao fim de cada etapa ou lote, rode `python3 ferramentas/validar.py --calc` e só marque como concluído com zero erros.
- Relate ao usuário, ao fim de cada etapa, em poucas linhas: o que foi feito, contagens e o próximo passo.

---

## 1. Contexto

- **Concurso:** Auditor do Banco Central do Brasil (nova denominação de Analista), área de Economia e Finanças. 100 vagas de Auditor. Banca FGV, contratada em 19/11/2026. Edital previsto até 30/12/2026. O concurso anterior (2024) foi do Cebraspe.
- **Cenário-base:** prova no fim de abril de 2027 (25/4/2027), recalibrado quando o edital trouxer a data.
- **Situação do candidato:** a teoria já está pronta (Macro, Micro, Finanças, Estatística e Econometria, COSIF e Direito Administrativo). Falta volume de treino no formato FGV, objetivo e discursivo. Português e RLM são as matérias de maior risco de eliminação.
- **Formato assumido até o edital:** objetivas em dois turnos (básicos e específicos), 5 alternativas (A a E), sem desconto por erro, nota mínima por bloco; discursiva com 2 ou 3 questões técnicas de 20 a 30 linhas, 20 pontos cada, corrigidas por espelho de itens.

### 1.1 Metas do banco

| Bloco | Quantidade | Observação |
|---|---|---|
| Objetivas inéditas no estilo FGV | 2.000, em 4 lotes | Sobre o mapa da seção 6 |
| Discursivas | D01 a D32 (seção 9), mais R1 a R7 se o edital trouxer redação | Enunciado, espelho e resposta-modelo |
| Fichas de provas reais FGV | Uma por questão das provas da seção 8.2 | Só metadados e link oficial; o enunciado fica no PDF da FGV |
| Aplicativo de treino | `app/treino.html`, offline | Bateria, simulado, revisão espaçada, discursiva, provas reais, painel |

### 1.2 Regras do usuário (inegociáveis)

1. **Gabarito sempre depois das questões, nunca junto.** No aplicativo, a resposta correta só aparece no fim da bateria. Em qualquer caderno impresso, todas as questões primeiro e o gabarito comentado no fim.
2. **Nenhuma referência ao órgão** (“BACEN”, “Banco Central”, “BCB”) em nomes de arquivo, pastas, capas, cabeçalhos, rodapés e no `<title>` do aplicativo. O usuário estuda num computador de trabalho. Dentro do texto das questões, o nome pode aparecer normalmente. Título neutro do aplicativo: **“Banco de Questões — Economia e Finanças”**.
3. Entregas fechadas e completas. Quando algo não estiver decidido aqui, decida e registre.
4. Texto limpo, sem marcadores de citação no meio das questões ou comentários.

---

## 2. Estrutura de pastas

```
CLAUDE.md                     este arquivo
PROGRESSO.md                  estado do trabalho (seção 15)
questoes/
  config.json                 pesos, blocos, mínimos, fases (seção 12.6)
  objetivas/
    macro.json  micro.json  setor-publico.json  financas.json
    estatistica.json  cosif.json  direito.json  portugues.json  rlm.json
  discursivas/
    D01.json ... D32.json  (R1.json ... R7.json se houver redação)
  reais.json                  fichas das provas reais FGV
  CHANGELOG.md                um registro por lote
ferramentas/
  validar.py                  validação (seção 11)
  build.py                    gera app/dados.js a partir de questoes/
app/
  treino.html                 aplicativo (HTML, CSS e JS num arquivo só)
  dados.js                    gerado pelo build.py; nunca editar à mão
saida/
  pacote-questoes.zip         pacote para levar à Biblioteca online (seção 16)
```

Cada arquivo de `objetivas/` contém uma lista JSON de questões daquela matéria. Cada discursiva é um objeto JSON num arquivo próprio.

---

## 3. Etapas

### Etapa 0 — Preparação
1. Criar a estrutura da seção 2.
2. Salvar `ferramentas/validar.py` exatamente como na seção 11.
3. Criar `questoes/config.json` com os valores padrão da seção 12.6.
4. Criar `PROGRESSO.md` a partir do modelo da seção 15.
5. Salvar os dois exemplos da seção 10 (FIN-0001 e D01) nos arquivos certos, com `lote: 0`.
6. Rodar o validador e confirmar zero erros.

### Etapa 1 — Aplicativo de treino
1. Escrever `ferramentas/build.py` (seção 12.1) e `app/treino.html` (seção 12).
2. Rodar o build e abrir o aplicativo com os exemplos do lote 0.
3. Testar (seção 12.8). Corrigir até passar.
4. Avisar o usuário de que o aplicativo já abre e que as questões chegam lote a lote.

### Etapas 2 a 4 — Lotes 1 a 3 de objetivas e discursivas
Para cada lote, matéria por matéria, na ordem: Finanças, Macro, Estatística, COSIF, Direito, Micro, Setor Público, Português, RLM.

Para cada matéria:
1. Ler na seção 6 os tópicos da matéria e a fatia de cálculo.
2. Dividir a cota da matéria no lote (tabela 3.1) entre os tópicos permitidos no lote, de forma equilibrada.
3. Gerar em blocos de até 25 questões por vez, seguindo as seções 4, 7 e 8.
4. Para cada bloco, aplicar a autorrevisão da seção 4.6 antes de gravar.
5. Gravar no JSON da matéria, rodar `validar.py --calc`, corrigir.
6. Revisão independente: depois de cada matéria, sorteie 10% das questões novas e revise como se fosse um corretor de banca, de preferência com um subagente que não viu a geração. Corrija o que ele apontar e aplique a mesma correção em questões parecidas.
7. Rodar `build.py`, atualizar `PROGRESSO.md`.

Depois de todas as matérias do lote: gerar as discursivas do lote (tabela 3.1), rodar `validar.py --calc --estrito`, registrar no `CHANGELOG.md`, gerar o pacote da seção 16 e avisar o usuário.

### Etapa 5 — Fichas de provas reais
Catalogar as provas da seção 8.2 em `reais.json` (seção 10.3): para cada questão, prova, turno, caderno (tipo), número, link oficial do PDF, gabarito definitivo e tópico do mapa. Fonte: site FGV Conhecimento. Se não houver acesso à internet nesta sessão, registrar no `PROGRESSO.md` e seguir com as outras etapas. Esta etapa pode ser feita entre os lotes 1 e 2; a prova da CVM 2024 (Analista, Mercado de Capitais) vem primeiro, porque é o simulado 0 do usuário.

### Etapa E — Quando sair o edital
1. Ler o edital inteiro.
2. Preencher em `config.json`: data da prova, turnos, número de questões por disciplina, pesos, blocos, mínimos por bloco e por disciplina, número de discursivas, pontos, linhas e critérios de língua.
3. Comparar o conteúdo programático com o mapa da seção 6. Criar tópicos novos (com slug e prioridade), marcar tópicos removidos como `"ativo": false` em `config.json`, e listar tudo no `PROGRESSO.md`.
4. Recalcular as fases do plano (seção 13) pela data da prova.
5. Se o edital trouxer redação, gerar R1 a R7.
6. Gerar o lote 4: 400 objetivas, distribuídas pelos pesos do edital, priorizando tópicos novos e os temas atuais da seção 7; ajustar discursivas ao número de linhas e pontos oficiais.
7. Validar, gerar o pacote, avisar o usuário com um resumo do que mudou.

### 3.1 Cotas por lote

| Matéria (arquivo) | Prefixo | Lote 1 | Lote 2 | Lote 3 | Lote 4 | Total |
|---|---|---|---|---|---|---|
| macro | MAC | 64 | 96 | 96 | 64 | 320 |
| micro | MIC | 38 | 57 | 57 | 38 | 190 |
| setor-publico | SPU | 26 | 39 | 39 | 26 | 130 |
| financas | FIN | 72 | 108 | 108 | 72 | 360 |
| estatistica | EST | 52 | 78 | 78 | 52 | 260 |
| cosif | COS | 46 | 69 | 69 | 46 | 230 |
| direito | DIR | 52 | 78 | 78 | 52 | 260 |
| portugues | POR | 30 | 45 | 45 | 30 | 150 |
| rlm | RLM | 20 | 30 | 30 | 20 | 100 |
| **Total** | | **400** | **600** | **600** | **400** | **2.000** |

- **Lote 1:** só tópicos de prioridade A. Discursivas D01 a D08.
- **Lotes 2 e 3:** 70% tópicos A e 30% tópicos B. Discursivas D09 a D16 (lote 2) e D17 a D32 (lote 3).
- **Lote 4:** distribuição pelos pesos do edital (a tabela acima é só o padrão se o edital não trouxer pesos).
- Numeração dos ids contínua por matéria entre lotes (FIN-0001 a FIN-0360).

---

## 4. Objetivas no padrão FGV

### 4.1 Formatos e redação do comando

Use as fórmulas da FGV, sem destacar palavras do comando (a prova real não destaca).

| formato | Comando típico | Alternativas |
|---|---|---|
| correta | “Assinale a afirmativa correta.” ou “Assinale a opção que …” | Cinco afirmações completas |
| incorreta | “Assinale a afirmativa incorreta.” | Quatro corretas e uma errada |
| afirmativas | “Analise as afirmativas a seguir.” (I, II, III, às vezes IV) … “Está correto o que se afirma em” | “(A) I, apenas.” “(B) II, apenas.” “(C) I e III, apenas.” “(D) II e III, apenas.” “(E) I, II e III.” — combinações variadas |
| vf | “Avalie se as afirmativas a seguir são verdadeiras (V) ou falsas (F).” … “As afirmativas são, respectivamente,” | “(A) V – F – V.” e outras sequências |
| colunas | “Relacione … A relação correta, de cima para baixo, é” | Sequências numéricas, como “1 – 3 – 2 – 4.” |
| caso | Situação hipotética com instituição, pessoa ou economia fictícia e dados | Conclusões aplicadas ao caso |
| calculo | Dados numéricos e pedido de um valor | Cinco valores, distratores vindos de erros típicos |
| grafico | Dados em tabela (o aplicativo mostra a tabela; não use imagens) | Interpretações |
| lacunas | “As lacunas do texto acima são, correta e respectivamente, preenchidas por” | Cinco combinações de termos |

Regras de forma:
- Alternativas terminam com ponto final. Valores no padrão brasileiro: R$ 1.000,00; 10% a.a.; 1,82.
- Nomes fictícios para pessoas e instituições (Banco Alfa, Instituição Financeira Beta, servidor João).
- Enunciados longos são normais na FGV, mas todo dado precisa ter função (dado útil ou distrator deliberado).
- Em questões com afirmativas, o campo `afirmativas` guarda os itens e o `enunciado` guarda a introdução e o comando final.

### 4.2 Distratores

Cada alternativa errada precisa explorar um erro identificável, registrado em `distratores`. Repertório:

- Palavra absoluta trocada: sempre, nunca, apenas, exclusivamente, vedado, facultado, obrigatoriamente.
- Órgão competente trocado (CMN por BC, BC por CVM, Copom por Diretoria Colegiada), ou prazo, quórum, autoridade alterados.
- Erros de conta: juros simples por compostos, taxa nominal por efetiva, 360 dias corridos por 252 úteis, desvio-padrão amostral por populacional, duration de Macaulay por modificada, fluxo no início por fim de período, sinal trocado, base de cálculo errada, porcentagem sobre o valor final em vez do inicial.
- Afirmação verdadeira em teoria, mas que não responde ao comando ou não vale para o caso.
- Afirmação quase igual à correta, com um detalhe trocado.
- Em Português: reescrita gramaticalmente correta que muda o sentido.

### 4.3 Proibições

- Alternativas do tipo “todas as anteriores” ou “nenhuma das anteriores”.
- Duas alternativas defensáveis, ou nenhuma.
- Pistas involuntárias: alternativa correta muito mais longa ou mais precisa, concordância que só uma alternativa satisfaz, termo do enunciado repetido só na correta.
- Copiar enunciados de provas reais, livros ou cursos. Questão “adaptada” aproveita só a ideia, com texto novo.
- Trechos longos de obras protegidas em Português: use texto autoral ou de domínio público.
- Fatos atuais sem data (“recentemente”). Escreva “em novembro de 2026”.
- Artigo de lei citado sem ter sido conferido no texto oficial.

### 4.4 Distribuições exigidas (por lote)

- Gabarito: cada letra entre 18% e 22% do lote.
- Formato: nenhum acima de 35% do lote.
- Dificuldade: cerca de 30% fácil (1), 50% média (2), 20% difícil (3).
- Cálculo por matéria: Finanças 45%, Estatística 40%, Micro 35%, Macro 25%, COSIF 30%, Setor Público 15%, RLM 60%, Direito e Português 0%.

### 4.5 Conferência de fatos e cálculos

- Toda questão de `formato: "calculo"` e toda questão com número calculado tem o campo `verificacao`: um código Python curto que refaz a conta a partir dos dados do enunciado e termina em `assert`, conferindo o valor da alternativa correta e, quando possível, os distratores. O validador executa esse código.
- Base legal: conferir no Planalto (planalto.gov.br) e nos normativos do CMN e do BC (busca de normas no site do BC). Se não for possível conferir nesta sessão, gravar com `"conferido": false`. Questões não conferidas aparecem no aplicativo com um selo “a conferir” e não entram em simulados.
- Temas atuais: usar os fatos da seção 7, que têm data de corte em dezembro de 2026, com `"tema_atual": true` e `"data_corte": "2026-12"`. Fatos novos só depois de conferidos em fonte oficial ou em imprensa de referência, com data.

### 4.6 Autorrevisão de cada questão (antes de gravar)

1. Exatamente uma alternativa correta, defensável diante de recurso.
2. Cada distrator corresponde a um erro real e está explicado.
3. O comando é inequívoco e a pergunta pode ser respondida só com o enunciado e o conteúdo do programa.
4. Nenhuma pista involuntária (seção 4.3).
5. Português correto, norma culta, sem ambiguidade.
6. Cálculo verificado por código; fato datado; artigo conferido.
7. O comentário explica o raciocínio em até 5 linhas.

---

## 5. Discursivas no padrão FGV

### 5.1 Formatos (`formato`)
- `subitens`: questão técnica dividida em (a), (b), (c), cada subitem com pontos próprios. Formato dominante na Receita Federal 2022 e na CVM 2024.
- `caso`: situação-problema com dados de uma instituição ou da economia; pede diagnóstico e recomendação.
- `grafico`: dados em tabela; pede contraste, relevância e proposta (padrão da CVM 2024, perfil Gestão).
- `calculo`: cálculo com interpretação (padrão da CVM 2024, Ciência de Dados).
- `redacao`: texto dissertativo-argumentativo (só se o edital trouxer).

### 5.2 Espelho
- 20 pontos por questão e até 30 linhas, até o edital definir outra coisa.
- 3 a 7 itens, cada um com descrição objetiva, pontos, palavras-chave que o corretor procura e regra de parcial: `proporcional` ou `por_elemento` (por exemplo, 0,5 por elemento citado, máximo 2,0).
- A soma dos itens é igual aos pontos da questão.
- Base legal pode valer ponto quando é central; não exigir número de artigo quando o conceito é o que importa.

### 5.3 Resposta-modelo
- Tamanho real de prova: 20 a 30 linhas manuscritas, cerca de 250 a 300 palavras.
- A primeira frase responde ao comando. Um bloco por subitem, na ordem do enunciado, iniciado pela letra. Mecanismo, efeito e conclusão. Termos técnicos que o espelho procura. Base legal quando o tema é regulação ou direito.
- `erros_comuns`: 3 a 5 erros que tiram ponto naquele tema.

### 5.4 Régua de expressão do aplicativo
Até o edital, o aplicativo aplica uma régua interna: até 2 pontos de desconto, 0,25 por erro de língua que prejudique o sentido, informados pelo próprio usuário na autocorreção. Quando o edital sair, substituir pela regra oficial em `config.json`.

---

## 6. Mapa de tópicos

Prioridade A: cai sempre e pesa. B: cai com frequência. O campo `topico` usa `slug-do-topico/subtopico-livre` (por exemplo, `politica-monetaria/canais`). “Discursiva” indica se o tópico costuma virar questão escrita.

### Macro (`macro`, MAC)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| contas-nacionais-bp | Contas nacionais e balanço de pagamentos | B | Identidades, cálculo de agregados, lançamentos no BP | Raro |
| islm-mundell-fleming | IS-LM, IS-MP, Mundell-Fleming, oferta agregada | A | Choques e políticas sob cada regime cambial, em caso hipotético | Sim |
| phillips-expectativas | Curva de Phillips, expectativas, credibilidade, inconsistência temporal | A | Afirmativas; taxa de sacrifício | Sim |
| politica-monetaria | Metas de inflação (meta contínua), regra de Taylor, canais de transmissão, juro neutro, compulsório, redesconto, compromissadas | A | Caso com decisão do Copom; cálculo pela regra de Taylor | Sim |
| divida-fiscal | Dívida pública, sustentabilidade, primário estabilizador, dominância fiscal | A | Cálculo da dinâmica da dívida; afirmativas | Sim |
| cambio | Paridades, regimes, intervenção esterilizada, swaps cambiais | A | Caso; cálculo de taxa a termo | Sim |
| crescimento-ciclos | Solow, regra de ouro, contabilidade do crescimento, ciclos | B | Cálculo de estado estacionário | Raro |
| novo-keynesiano | IS dinâmica, Phillips novo-keynesiana, princípio de Taylor, orientação futura | A | Afirmativas conceituais | Sim |

### Micro (`micro`, MIC)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| consumidor | Preferências, Slutsky, excedente, elasticidades | A | Cálculo com Cobb-Douglas e quase-linear | Raro |
| firma | Produção e custos | B | Cálculo de custo e oferta | Raro |
| estruturas-mercado | Monopólio, discriminação de preços, Cournot, Bertrand, Stackelberg, concorrência monopolística | A | Equilíbrio e bem-estar | Às vezes |
| jogos | Nash, dominância, jogos sequenciais e repetidos | A | Matriz de payoffs e árvore | Às vezes |
| equilibrio-geral | Edgeworth, teoremas do bem-estar, Pareto | B | Afirmativas | Raro |
| falhas-regulacao | Externalidades, bens públicos, monopólio natural, regulação, captura | A | Caso de política pública | Sim |
| informacao-assimetrica | Seleção adversa, risco moral, sinalização, triagem | A | Caso bancário: crédito, seguro de depósitos | Sim |
| incerteza | Utilidade esperada, aversão ao risco, equivalente certeza, prêmio de risco | A | Cálculo | Às vezes |

### Setor Público e Economia Brasileira (`setor-publico`, SPU)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| tributacao-reforma | Incidência, peso morto, princípios; reforma do consumo (IVA dual, CBS, IBS, Imposto Seletivo, transição) | A | Cálculo de incidência; afirmativas sobre a transição | Sim |
| orcamento-lrf-arcabouco | Orçamento, LRF, arcabouço fiscal (LC 200/2023), resultados primário e nominal, NFSP | A | Conceitos e cálculos | Sim |
| economia-brasileira | Plano Real, tripé, crises, política econômica recente | B | Interpretação de dados | Contexto |

### Finanças (`financas`, FIN)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| matematica-financeira | Taxas, equivalência, séries, SAC e Price, VPL, TIR | A | Cálculo sem calculadora financeira | Raro |
| renda-fixa | Preço e taxa, duration, convexidade, ETTJ, títulos públicos (LTN, NTN-B, LFT) | A | Cálculo e leitura de curva (discursiva da CVM 2024) | Sim |
| acoes-avaliacao | Gordon, fluxo de caixa descontado, múltiplos, CAPM, APT, eficiência de mercado | A | Cálculo | Às vezes |
| carteiras | Markowitz, fronteira eficiente, Sharpe, beta | A | Variância de carteira com dois ativos | Às vezes |
| derivativos | Termo, futuros de DI e dólar, swaps, opções, paridade put-call, binomial, Black-Scholes, gregas, hedge | A | Caso de hedge com cálculo | Sim |
| risco | VaR, expected shortfall, backtesting; crédito (PD, LGD, EAD, perda esperada); liquidez (LCR, NSFR); operacional | A | VaR paramétrico; conceitos | Sim |
| regulacao-prudencial-sfn | Basileia III, patrimônio de referência, RWA, colchões, alavancagem, segmentação; resolução; FGC; papéis de CMN, BC, CVM | A | Afirmativas com competência trocada | Sim |

### Estatística e Econometria (`estatistica`, EST)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| probabilidade | Probabilidade, variáveis aleatórias, distribuições (binomial, Poisson, normal, t, qui-quadrado, F) | A | Cálculo | Raro |
| inferencia | Estimadores, intervalos, testes, erros tipo I e II, poder, p-valor | A | Leitura de saída | Às vezes |
| regressao | MQO, hipóteses, Gauss-Markov, R², testes t e F, dummies, formas funcionais | A | Saída de regressão em tabela para interpretar | Sim |
| problemas-regressao | Heterocedasticidade, autocorrelação, multicolinearidade, endogeneidade, variáveis instrumentais; testes de White, Breusch-Pagan, Durbin-Watson, Hausman | A | Diagnóstico | Sim |
| series-temporais | Estacionariedade, ARIMA, FAC e FACP, raiz unitária (ADF), cointegração, VAR, GARCH | A | Identificação e interpretação | Às vezes |
| painel-mle-escolha | Painel (efeitos fixos e aleatórios, Hausman), máxima verossimilhança, logit e probit, Tobit, Heckman | B | Interpretação aplicada a crédito | Às vezes |
| amostragem-indices | Amostragem; números-índice (Laspeyres, Paasche, Fisher); deflação | B | Cálculo | Raro |

### COSIF e Contabilidade de Instituições Financeiras (`cosif`, COS)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| estrutura-cosif | Estrutura, plano de contas, demonstrações | B | Afirmativas | Raro |
| res-4966 | Resolução CMN 4.966/2021: classificação (custo amortizado, VJORA, VJR), perda esperada em três estágios, hedge | A | Caso de classificação e provisão | Sim |
| operacoes-credito | Operações de crédito, renegociação, ativo problemático, provisão | A | Cálculo de provisão | Sim |
| tvm-derivativos-cambio | TVM, derivativos, câmbio, compromissadas | B | Lançamentos | Raro |
| pr-consolidacao | Patrimônio de referência, consolidação prudencial | B | Conceitos | Às vezes |
| controles-auditoria | Controles internos, controles preventivos, relatório com ressalva, principais assuntos de auditoria | B | Caso (padrão CVM 2024) | Sim |

### Direito (`direito`, DIR)
| slug | Conteúdo | Prio. | Como a FGV cobra | Discursiva |
|---|---|---|---|---|
| normas-sfn | Lei 4.595/1964, LC 179/2021, Lei 13.506/2017, Lei 6.024/1974, DL 2.321/1987, Lei 9.447/1997, LC 105/2001, Lei 12.865/2013 | A | Lei seca e competências trocadas | Sim |
| administrativo-geral | Princípios, organização, atos, poderes, agentes (Lei 8.112/1990), processo administrativo (Lei 9.784/1999) | A | Lei seca e casos | Às vezes |
| licitacoes | Lei 14.133/2021: modalidades, critérios, dispensa, inexigibilidade, contratos | A | Prazos e hipóteses | Às vezes |
| improbidade-responsabilidade | Lei 8.429/1992 com a Lei 14.230/2021, responsabilidade civil do Estado, controle | A | Casos e jurisprudência do STF | Sim |
| constituicao-economica | Arts. 164 e 192 da Constituição; PEC 65/2023 (só como tema atual, sem tratar como aprovada) | B | Lei seca | Sim |

### Português (`portugues`, POR) — todos A
`interpretacao`, `tipologia` (tipos e modos de organização do discurso), `semantica` (sentido de palavras e conectivos), `coesao`, `reescrita` (“mantendo o sentido”), `pontuacao`, `concordancia`, `regencia-crase`, `colocacao`, `funcoes-linguagem`. Sempre a partir de um texto-base de 120 a 300 palavras, que pode ser compartilhado por 2 a 4 questões (campo `texto_base_id`).

### RLM (`rlm`, RLM) — todos A
`logica-proposicional` (equivalências e negações), `argumentacao`, `conjuntos`, `contagem`, `probabilidade`, `sequencias`, `porcentagem`. Enunciados contextualizados, no estilo FGV.

Inglês só entra se o edital incluir (prioridade C, criar a matéria na Etapa E).

---

## 7. Temas atuais (data de corte: dezembro de 2026)

Use estes fatos nas questões com `"tema_atual": true` e `"data_corte": "2026-12"`. Não acrescente números que não estejam aqui sem conferir.

| Tema | Fatos | O que pode ser cobrado | Matérias |
|---|---|---|---|
| Política monetária em 2026 | Selic em 15% em janeiro de 2026; cortes ao longo do ano até 13,75%. Em 4/11/2026 o Copom manteve a taxa por unanimidade e encerrou o “ciclo de calibração”. Projeções do Copom: IPCA de 5,6% em 2026, 4,7% em 2027 e 3,5% no horizonte relevante (segundo trimestre de 2028), com riscos assimétricos para cima. Focus: 2026 acima do teto de 4,5% | Canais de transmissão, juro neutro, por que pausar, regra de Taylor, comunicação | Macro |
| Meta contínua | Desde 2025: meta de 3% com intervalo de 1,5 p.p., aferida mês a mês pelo IPCA de 12 meses; descumprimento após seis meses consecutivos fora do intervalo; nota no Relatório de Política Monetária e carta aberta ao Ministro da Fazenda | Descumprimento, obrigações, credibilidade | Macro |
| Fiscal | A IFI alertou, em 2026, que o próximo mandato enfrentará decisões fiscais difíceis | Sustentabilidade da dívida, arcabouço, dominância fiscal | Macro e Setor Público |
| Nobel de Economia de 2026 | Robert Hall e Michael Woodford, “pelos fundamentos microeconômicos da estabilização macroeconômica”; modelos usados por bancos centrais; Woodford ligado à orientação futura; Hall, ao consumo com expectativas racionais | Modelo novo-keynesiano, orientação futura, princípio de Taylor | Macro |
| Caso Master e FGC | Liquidação extrajudicial do Banco Master em 18/11/2025; do Will Bank em janeiro de 2026. O FGC pagou cerca de R$ 40 bilhões no Master e R$ 6,3 bilhões no Will; a liquidez do fundo caiu cerca de 41% e os bancos anteciparam contribuições. Em janeiro de 2026 o CMN aprovou mudanças no estatuto e no regulamento do FGC: apoio à transferência de controle ou de ativos e passivos antes da liquidação, prazo formal de 3 dias para pagamentos, transparência do saldo coberto por associada, possibilidade de exigir aportes maiores. Regras contra o uso excessivo de captação coberta valem desde 1/6/2026. O BRB precisou de acordo de socorro em 2026 | Risco moral, seguro de depósitos, regimes especiais, supervisão, disciplina de mercado | Micro, Finanças, Direito |
| PEC 65/2023 | Aprovada na CCJ do Senado em 10/6/2026, aguardando plenário (49 votos em dois turnos). Insere na Constituição a autonomia técnica, operacional, administrativa, orçamentária e financeira do BC, como instituição de natureza especial, e prevê atuação para preservar a liquidez em grave disfuncionalidade dos mercados. Hoje a autonomia técnica e operacional vem da LC 179/2021 e a relação financeira BC–Tesouro, da Lei 13.820/2019 | Argumentos a favor e contra, mandatos, controle, captura | Direito, Macro |
| Pix | Proposta de incluir o Pix na Constituição cobrada no Senado em 2026; novas regras antifraude | Concorrência, infraestrutura pública, BC regulador e operador | Micro, Finanças |
| Reforma tributária | 2026 foi ano-teste (CBS de 0,9% e IBS de 0,1%, compensáveis). Em 1/1/2027 a CBS substitui PIS e Cofins, começa o Imposto Seletivo e o IPI é zerado, exceto para a Zona Franca de Manaus. ICMS e ISS caem a partir de 2029 até a extinção em 2033. O TCU calculou alíquota de referência da CBS de 11,3% para 2027. Base: EC 132/2023 e LC 214/2025 | IVA dual, não cumulatividade, destino, incidência, efeito sobre a inflação medida | Setor Público, Macro |
| Criptoativos e stablecoins | Marco legal de 2022 (Lei 14.478/2022) e regulamentação do BC para prestadoras de serviços de ativos virtuais publicada no fim de 2025; Drex e tokenização | Riscos cambiais, de lavagem e de estabilidade | Finanças, Direito |
| Risco cibernético | Ataque a um prestador de tecnologia conectado às contas reserva, em 2025 | Resiliência operacional, serviços de TI terceirizados | Finanças |
| Clima | COP30 em Belém (2025); ISSB e títulos verdes já cobrados pela FGV na CVM 2024 | Riscos físicos e de transição, gestão do risco social, ambiental e climático | Finanças |
| Choques externos | Tarifas dos EUA sobre produtos brasileiros desde 2025; choques geopolíticos e de energia | BP, câmbio, choque de oferta e reação do BC | Macro |
| Crédito | Resolução CMN 4.966/2021 em vigor desde 2025 (perda esperada); famílias endividadas com juros altos | Provisões, ciclo de crédito, estabilidade | COSIF, Finanças |
| Inteligência artificial | Tema da redação da CVM 2024 | Uso em crédito e fraude, viés, explicabilidade, supervisão | Transversal |

---

## 8. O que a FGV já cobrou

### 8.1 Discursivas reais e como adaptar

| Prova | O que foi cobrado | Como vira treino |
|---|---|---|
| CVM 2024, Mercado de Capitais, Q2 (20 pontos) | Curva de juros positivamente inclinada, achatada e invertida; efeitos em renda fixa pré e pós, curto e longo prazo (4,0); impacto da alta de juros em ações (4,0); estratégias com DI futuro, swap, put, venda de futuro de índice, straddle ou strangle (4,0); investimentos sustentáveis sob política monetária restritiva (4,0); ISSB (2,0); títulos verdes (2,0) | D15 e D16 |
| CVM 2024, Mercado de Capitais, Q1 (20 pontos) | Fundos imobiliários pela Resolução CVM 175: norma, conceito, captação, regime fechado e prazo, denominação, constituição, integralização, administradores (0,5 cada, máximo 3,5), ativos (0,5 cada, máximo 2,5) | Modelo de questão de norma com lista paga por elemento: D19, D28 |
| CVM 2024, Contabilidade e Auditoria | Propriedade para investimento (transferência e alienação); risco de perda de ativos, contas afetadas, controles preventivos, relatório com ressalva, PAA; redação em inglês sobre IA (estrutura 2, gramática 3, léxico 2, comando 2, linhas 1) | D29, D24 |
| CVM 2024, Gestão | Leitura de gráficos com contraste, relevância e proposta; agências reguladoras: nomeação e aprovação pelo Senado, vedações, conflito de interesses e captura, vedação de atividade político-partidária, atos normativos conjuntos (4,0 cada) | D14 e questões de gráfico |
| CVM 2024, Contabilidade Pública | Reavaliação de ativos; despesa com pessoal por Poder e ente na LRF | Orçamento e LRF |
| CVM 2024, Ciência de Dados | Árvore de decisão e ganho de informação; modelagem dimensional e Python | D26 |
| Receita Federal 2022, Auditor (30 pontos cada) | Q1: contribuições sobre a folha e base constitucional, lançamento para prevenir decadência durante liminar, legitimidade da União para cobrança (10 cada). Q2: improbidade (posse condicionada à declaração de bens, evolução patrimonial incompatível, indisponibilidade de bem de família, lesão ao erário, acordo de não persecução civil, irretroatividade da Lei 14.230; 5 cada) | D31 e processo sancionador (D30) |
| Receita Federal 2022, Analista | Imunidade de templo em imóvel alugado, contribuinte individual, retenção de IR | Modelo de caso com vários enquadramentos |
| Senado 2022 | Analista Legislativo: 2 questões de 40 pontos, uma de administração financeira e orçamentária. Consultor: 5 questões por especialidade | Questões de orçamento e arcabouço |

### 8.2 Provas reais para as fichas (Etapa 5), em ordem de prioridade
1. CVM 2024 — Analista, Perfil 4, Mercado de Capitais (manhã e tarde) e Inspetor, Perfis 1 e 2.
2. Receita Federal 2022 — Auditor-Fiscal (manhã e tarde).
3. Senado 2022 — Consultor Legislativo, Política Econômica e Finanças Públicas; Políticas Microeconômicas; Economia do Trabalho, Renda e Previdência.
4. CVM 2024 — Analista, Perfis 6 (Contabilidade Pública) e 7 (Ciência de Dados), só para Português, RLM e Estatística.
5. Outras provas FGV de nível superior de 2022 a 2026 com Português e RLM, para completar esses dois bancos.

Fonte: site FGV Conhecimento (conhecimento.fgv.br), páginas de cada concurso, cadernos e gabaritos definitivos.

---

## 9. Lista de discursivas

### Macro e Setor Público
- **D01.** Meta contínua: descumprimento, obrigações do BC e papel das expectativas. (Pronta no exemplo da seção 10.2.)
- **D02.** Copom interrompe os cortes com a Selic em 13,75%: juro neutro, política contracionista e o risco de cortar cedo com expectativas desancoradas.
- **D03.** Regra de Taylor: escrever a regra, calcular a taxa implícita com dados fornecidos e explicar o princípio de Taylor. (`calculo`)
- **D04.** Nobel de 2026: Phillips novo-keynesiana, IS dinâmica e orientação futura.
- **D05.** Dominância fiscal: conceito, sinais e consequências para a política monetária; ligação com o arcabouço fiscal.
- **D06.** Sustentabilidade da dívida: dinâmica, papel de r menos g e primário estabilizador, com cálculo. (`calculo`)
- **D07.** Choque externo (tarifas ou petróleo) sob câmbio flutuante: BP, câmbio, inflação e reação a choque de oferta.
- **D08.** Intervenção cambial: swaps, leilões de linha, reservas e esterilização; quando intervir.
- **D09.** Reforma tributária: IVA dual, não cumulatividade, cronograma e efeito sobre a leitura da inflação.
- **D10.** Incidência tributária e peso morto com elasticidades dadas; aplicação ao Imposto Seletivo. (`calculo`)

### Micro e regulação
- **D11.** Seguro de depósitos e risco moral: banco que cresce captando com garantia do FGC; instrumentos de correção. (`caso`)
- **D12.** Seleção adversa no crédito e racionamento; garantias, cadastro positivo e Open Finance.
- **D13.** Concorrência bancária com Pix e Open Finance: custos de troca, efeitos de rede, BC como regulador e operador.
- **D14.** Captura regulatória e autonomia: LC 179/2021 e PEC 65/2023, argumentos a favor e contra.

### Finanças e risco
- **D15.** Curva de juros: formatos, efeito da política monetária em carteiras pré e pós, hedge com DI futuro e swap.
- **D16.** Risco de taxa de juros da carteira bancária: duration, convexidade, descasamento e hedge. (`calculo`)
- **D17.** VaR e expected shortfall: cálculo para dois ativos, limites do VaR, backtesting e a troca feita por Basileia. (`calculo`)
- **D18.** Risco de liquidez: LCR, NSFR e lições de captação cara e curta. (`caso`)
- **D19.** Basileia III: patrimônio de referência, RWA, colchões, alavancagem e segmentação proporcional.
- **D20.** Regimes de resolução: intervenção, RAET e liquidação extrajudicial; papel do FGC e as regras novas.
- **D21.** Criptoativos e stablecoins: riscos, regulamentação das prestadoras, tokenização e Drex.
- **D22.** Risco cibernético e de terceiros no SFN: resiliência operacional e segurança cibernética. (`caso`)
- **D23.** Risco climático: canais físico e de transição, gestão do risco, testes de estresse, ISSB e títulos verdes.
- **D24.** Inteligência artificial no sistema financeiro: oportunidades, riscos e papel do supervisor.

### Estatística e econometria
- **D25.** Saída de regressão de um modelo de inadimplência: coeficientes, significância, R², heterocedasticidade e correção. (`grafico`, com tabela de saída)
- **D26.** Logit para probabilidade de default: razão de chances, efeito marginal, matriz de confusão e ligação com a perda esperada. (`calculo`)
- **D27.** Séries de inflação: estacionariedade, ADF, ARIMA contra VAR, previsão.

### COSIF e auditoria
- **D28.** Resolução CMN 4.966/2021: classificação, perda esperada em três estágios, efeito no resultado e no capital. (`caso`)
- **D29.** Controles internos em instituição financeira: risco de perda de ativos, controles preventivos, relatório com ressalva e PAA. (`caso`)

### Direito
- **D30.** Processo administrativo sancionador do BC (Lei 13.506/2017): infrações, penalidades, termo de compromisso e acordo administrativo em processo de supervisão.
- **D31.** Improbidade após a Lei 14.230/2021: dolo, enriquecimento ilícito, acordo de não persecução civil e irretroatividade.
- **D32.** Licitação de solução de TI (Lei 14.133/2021): modalidade, critério de julgamento, dispensa e inexigibilidade, riscos do contrato. (`caso`)

Discursivas sem formato indicado usam `subitens`.

### Redação (só se o edital trouxer) — `redacao`, 20 a 30 linhas
R1. Inflação, juros altos e poder de compra das famílias. R2. Inclusão financeira digital e aumento das fraudes. R3. Inteligência artificial e o futuro do trabalho qualificado. R4. Financiamento da transição energética. R5. Endividamento das famílias e educação financeira. R6. Confiança nas instituições públicas. R7. Tributação e desigualdade.

Espelho de redação: estrutura e coerência 4; argumentação 6; atendimento ao tema 4; norma culta 4; número de linhas 2.

---

## 10. Esquemas e exemplos

### 10.1 Objetiva — campos

| Campo | Tipo | Regra |
|---|---|---|
| id | texto | Prefixo da matéria + número de 4 dígitos (FIN-0001) |
| materia | texto | Nome do arquivo sem `.json` |
| topico | texto | `slug/subtopico` da seção 6 |
| prioridade | “A”, “B” ou “C” | Do mapa |
| formato | texto | Um dos formatos da seção 4.1 |
| dificuldade | 1, 2 ou 3 | |
| texto_base_id | texto, opcional | Português: id do texto compartilhado, guardado em `textos` no mesmo arquivo (ver abaixo) |
| tabela | lista de listas, opcional | Para `grafico` e casos com dados; primeira linha é o cabeçalho |
| enunciado | texto | Introdução e comando |
| afirmativas | lista de textos | Obrigatória em `afirmativas`, `vf` e `colunas`; vazia nos demais |
| alternativas | objeto A a E | Cinco textos |
| gabarito | letra | |
| comentario | texto | Até 5 linhas |
| distratores | objeto | Uma explicação para cada letra errada |
| verificacao | texto, opcional | Código Python com `assert`; obrigatório em `calculo` |
| base_legal | lista de textos | Normas e artigos conferidos |
| tema_atual | booleano | |
| data_corte | “AAAA-MM” | Obrigatório se `tema_atual` for verdadeiro |
| fonte | texto | “inedita” ou “adaptada: CVM 2024 Q2” |
| lote | número | 0 a 4 |
| conferido | booleano | Falso se base legal ou fato não foi conferido |

Português: o arquivo `portugues.json` é um objeto `{"textos": [{"id": "T001", "titulo": "...", "texto": "...", "fonte": "autoral"}], "questoes": [...]}`. Os demais arquivos são listas de questões. O validador aceita os dois formatos.

### 10.2 Exemplos

Objetiva:

```json
{
  "id": "FIN-0001",
  "materia": "financas",
  "topico": "renda-fixa/duration",
  "prioridade": "A",
  "formato": "calculo",
  "dificuldade": 1,
  "enunciado": "Um título prefixado sem cupom paga R$ 1.000,00 daqui a 2 anos e é negociado à taxa de 10% ao ano, capitalizada anualmente. A duration de Macaulay e a duration modificada desse título são, respectivamente,",
  "afirmativas": [],
  "alternativas": {
    "A": "2,00 anos e 1,82.",
    "B": "2,00 anos e 2,20.",
    "C": "1,82 ano e 2,00.",
    "D": "1,00 ano e 0,91.",
    "E": "2,00 anos e 2,00."
  },
  "gabarito": "A",
  "comentario": "Sem cupom, a duration de Macaulay é o próprio prazo (2 anos). A modificada é a de Macaulay dividida por (1 + taxa): 2 ÷ 1,10 ≈ 1,82.",
  "distratores": {
    "B": "Multiplicou por (1 + taxa) em vez de dividir.",
    "C": "Inverteu Macaulay e modificada.",
    "D": "Dividiu o prazo por 2, como se houvesse cupom semestral.",
    "E": "Esqueceu o ajuste da duration modificada."
  },
  "verificacao": "mac = 2.0\nmod = mac / 1.10\nassert round(mod, 2) == 1.82\nassert round(mac * 1.10, 2) == 2.20\nassert round(mod / 2, 2) == 0.91",
  "base_legal": [],
  "tema_atual": false,
  "fonte": "inedita",
  "lote": 0,
  "conferido": true
}
```

Discursiva (`questoes/discursivas/D01.json`):

```json
{
  "id": "D01",
  "materia": "macro",
  "formato": "subitens",
  "enunciado": "A inflação ao consumidor acumulada em 12 meses permaneceu acima do limite superior do intervalo de tolerância ao longo de 2026, e o Copom manteve a Selic em nível contracionista. Com base no regime de metas vigente desde 2025:\n\n(a) explique como se caracteriza o descumprimento da meta e quais são as obrigações do Banco Central nesse caso;\n\n(b) descreva os canais pelos quais uma Selic contracionista reduz a inflação;\n\n(c) explique por que expectativas desancoradas aumentam o custo de trazer a inflação de volta à meta.",
  "tabela": [],
  "linhas_max": 30,
  "pontos": 20,
  "espelho": [
    {"item": "a1", "descricao": "Meta de 3% com intervalo de 1,5 p.p., fixada pelo CMN e apurada continuamente pelo IPCA acumulado em 12 meses", "pontos": 2.0, "palavras_chave": ["meta contínua", "3%", "1,5 ponto percentual", "IPCA em 12 meses"], "parcial": "proporcional"},
    {"item": "a2", "descricao": "Descumprimento: inflação fora do intervalo por seis meses consecutivos", "pontos": 2.0, "palavras_chave": ["seis meses consecutivos"], "parcial": "proporcional"},
    {"item": "a3", "descricao": "Nota no Relatório de Política Monetária e carta aberta ao Ministro da Fazenda com causas, providências e prazo de retorno", "pontos": 2.0, "palavras_chave": ["carta aberta", "Ministro da Fazenda", "Relatório de Política Monetária", "providências", "prazo"], "parcial": "proporcional"},
    {"item": "b", "descricao": "Canais, 2,0 cada, até quatro: juros e crédito (demanda e hiato), câmbio (comercializáveis), expectativas, preços de ativos e riqueza", "pontos": 8.0, "palavras_chave": ["crédito", "hiato do produto", "câmbio", "expectativas", "efeito riqueza"], "parcial": "por_elemento"},
    {"item": "c1", "descricao": "Curva de Phillips com expectativas: inflação depende da inflação esperada, do hiato e de choques", "pontos": 3.0, "palavras_chave": ["curva de Phillips", "inflação esperada"], "parcial": "proporcional"},
    {"item": "c2", "descricao": "Expectativas acima da meta exigem hiato mais negativo ou juros altos por mais tempo (maior taxa de sacrifício); credibilidade reduz o custo", "pontos": 3.0, "palavras_chave": ["taxa de sacrifício", "credibilidade"], "parcial": "proporcional"}
  ],
  "resposta_modelo": "(a) Desde 2025 vigora a meta contínua: o CMN fixa a meta de 3% com tolerância de 1,5 ponto percentual, e o cumprimento é aferido mês a mês pelo IPCA acumulado em 12 meses, e não mais só no ano-calendário. Há descumprimento quando a inflação permanece fora do intervalo por seis meses consecutivos. Nesse caso, o Banco Central deve divulgar nota no Relatório de Política Monetária e carta aberta ao Ministro da Fazenda com as causas, as providências adotadas e o prazo esperado para o retorno ao intervalo.\n\n(b) A Selic contracionista eleva os juros de mercado e encarece o crédito, reduzindo consumo e investimento e abrindo hiato do produto negativo, o que desacelera sobretudo a inflação de serviços. O diferencial de juros tende a apreciar o câmbio, barateando os bens comercializáveis. A sinalização firme ancora as expectativas, que entram diretamente na formação de preços e salários. Por fim, juros altos reduzem o preço dos ativos e o efeito riqueza.\n\n(c) Pela curva de Phillips com expectativas, a inflação corrente depende da inflação esperada, do hiato e de choques de oferta. Se as expectativas estão acima da meta, a política monetária precisa produzir hiato mais negativo, ou mantê-lo por mais tempo, para obter a mesma queda da inflação: a taxa de sacrifício aumenta. Por isso a credibilidade do Banco Central reduz o custo da desinflação.",
  "erros_comuns": [
    "Dizer que a meta é apurada só em dezembro (regra antiga do ano-calendário).",
    "Esquecer a carta aberta ou endereçá-la ao Presidente da República.",
    "Listar canais sem explicar o mecanismo de cada um.",
    "Tratar expectativas como canal sem ligá-las à curva de Phillips."
  ],
  "tema_atual": true,
  "data_corte": "2026-12",
  "fonte": "inedita",
  "lote": 0,
  "conferido": true
}
```

### 10.3 Ficha de prova real (`questoes/reais.json`, lista)

```json
{"prova": "CVM 2024", "cargo": "Analista - Perfil 4 - Mercado de Capitais", "turno": "tarde", "tipo": 1, "questao": 12, "link": "https://conhecimento.fgv.br/...pdf", "gabarito": "C", "topico": "financas/derivativos", "materia": "financas"}
```
Use `"gabarito": "anulada"` para questões anuladas. Registre também o link do gabarito definitivo em `config.json` (`provas_reais`).

---

## 11. Validador

Salvar como `ferramentas/validar.py`, sem alterações (melhorias só se necessárias, registradas no `CHANGELOG.md`).

```python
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
```

---

## 12. Aplicativo de treino (`app/treino.html`)

Um único arquivo HTML com CSS e JS embutidos, que funciona aberto direto do disco (`file://`), sem servidor e sem internet. Por isso os dados chegam por `<script src="dados.js">`, e não por `fetch`.

### 12.1 `ferramentas/build.py`
- Lê `questoes/objetivas/*.json` (aceitando lista ou objeto com `textos` e `questoes`), `questoes/discursivas/*.json`, `questoes/reais.json` e `questoes/config.json`.
- Recusa rodar se o validador acusar erro (chama `validar.py` antes).
- Gera `app/dados.js` com `window.BANCO = {...};` contendo `gerado_em`, `versao`, `config`, `textos`, `objetivas`, `discursivas`, `reais`.
- Imprime as contagens.

### 12.2 Identidade
- `<title>` e cabeçalho: **Banco de Questões — Economia e Finanças**. Nenhuma menção ao órgão em título, cabeçalho ou rodapé.
- Visual da Biblioteca de teoria do usuário: fundo pedra `#e7e4df`, cartões claros, acento tijolo `#c8371e`, texto escuro; tema noturno com fundo `#171513`. Fonte do sistema. Funciona bem em tela de notebook e em celular.

### 12.3 Abas
1. **Bateria**
   - Filtros: matéria, tópico, prioridade, formato, dificuldade, só temas atuais, só inéditas para mim, só as que errei.
   - Quantidade (10, 20, 30 ou livre) e cronômetro regressivo de 3 min por questão (configurável).
   - Uma questão por tela, com navegação, marcação de resposta e “marcar para revisar”. Texto-base de Português ao lado (ou acima, no celular). Tabela quando houver.
   - **Nenhuma indicação de certo ou errado durante a bateria.**
   - No fim: acertos, tempo, desempenho por matéria; depois, questão por questão, a resposta dada, o gabarito, o comentário e o distrator correspondente à letra marcada.
   - Para cada erro, o usuário marca a causa: conteúdo, leitura, conta, pegadinha ou tempo.
2. **Simulado**
   - Monta a prova pela proporção de `config.json` (padrão até o edital: 100 questões, Português 15, RLM 10 e o restante pelos pesos de matéria), em dois blocos (básicos e específicos), com tempo total.
   - Só usa questões com `conferido: true`, priorizando as nunca respondidas.
   - Resultado por bloco e por matéria, com alerta se algum mínimo de `config.json` não for atingido.
   - Correção só no fim, como na bateria.
3. **Revisão**
   - Revisão espaçada em cinco caixas: 1, 3, 7, 15 e 30 dias. Erro em bateria ou simulado manda a questão para a caixa 1. Acerto na revisão sobe uma caixa; erro volta para a 1. Acerto na caixa 5 arquiva.
   - Mostra quantas vencem hoje. Mesma regra de gabarito no fim da sessão.
4. **Discursiva**
   - Lista D01 a D32 com status (não feita, feita, nota).
   - Tela de prova: enunciado, tabela se houver, cronômetro de 30 min, área de texto com contador aproximado de linhas (cada parágrafo conta `ceil(caracteres / 70)` linhas, mínimo 1) e limite visual de `linhas_max`. Opção “escrevi à mão” para pular a digitação.
   - Depois de enviar: espelho com cada item marcável (integral, metade, zero; nos itens `por_elemento`, contador de elementos), desconto de expressão da seção 5.4, nota final, resposta-modelo e erros comuns.
   - Guarda texto, nota e data de cada tentativa.
5. **Provas reais**
   - Lista das fichas por prova, com link para o PDF oficial.
   - Folha de respostas digital: o usuário marca as respostas da prova inteira e só então vê o gabarito e a nota por matéria.
6. **Painel**
   - Acerto por matéria e por tópico (total e últimos 7 dias), tempo médio por questão, causas de erro, média das discursivas, questões feitas por semana contra a meta da fase atual (seção 13), revisões pendentes.
   - Destaque para Português e RLM, as matérias de maior risco.
7. **Imprimir caderno**
   - Escolhe filtros e quantidade, gera uma página de impressão com todas as questões primeiro e o gabarito comentado no fim. Cabeçalho e rodapé neutros.

Questões com `conferido: false` aparecem com o selo “a conferir” nas baterias e ficam fora de simulados.

### 12.4 Armazenamento
- `localStorage`, sempre dentro de `try/catch`, com as chaves: `bt.q.respostas` (histórico de respostas), `bt.q.srs` (caixas e vencimentos), `bt.q.erros` (causas), `bt.q.marcadas`, `bt.d.tentativas` (discursivas), `bt.reais` (folhas de respostas), `bt.cfg` (preferências).
- Botões “Exportar progresso” e “Importar progresso” (arquivo `progresso-AAAA-MM-DD.json`), porque o armazenamento vale só para aquele navegador e aquele aparelho.
- Se o `localStorage` falhar, o aplicativo continua funcionando na sessão e avisa que o progresso não será salvo.

### 12.5 Robustez
- Nenhuma dependência externa (sem CDN).
- O aplicativo usa ids estáveis: questões novas não bagunçam o histórico.
- Questões removidas do banco ficam no histórico, mas não aparecem em baterias.

### 12.6 `questoes/config.json` (valores padrão)

```json
{
  "versao": 1,
  "data_prova": "2027-04-25",
  "edital_publicado": false,
  "tempo_por_questao_seg": 180,
  "simulado": {
    "total": 100,
    "blocos": {
      "basicos": {"portugues": 15, "rlm": 10},
      "especificos": {"pesos": {"macro": 16, "micro": 10, "setor-publico": 7, "financas": 18, "estatistica": 14, "cosif": 12, "direito": 13}}
    },
    "tempo_total_min": 300,
    "minimo_bloco": 0.5,
    "minimo_materia": 0.0
  },
  "discursiva": {"pontos": 20, "linhas_max": 30, "tempo_min": 30, "desconto_por_erro": 0.25, "desconto_max": 2.0},
  "fases": [
    {"nome": "Diagnóstico FGV", "inicio": "2026-12-14", "fim": "2027-01-10", "objetivas_semana": 90, "discursivas_semana": 1},
    {"nome": "Volume", "inicio": "2027-01-11", "fim": "2027-02-28", "objetivas_semana": 135, "discursivas_semana": 2},
    {"nome": "Simulados", "inicio": "2027-03-01", "fim": "2027-04-11", "objetivas_semana": 150, "discursivas_semana": 3},
    {"nome": "Reta final", "inicio": "2027-04-12", "fim": "2027-04-24", "objetivas_semana": 100, "discursivas_semana": 2}
  ],
  "topicos_inativos": [],
  "provas_reais": []
}
```

### 12.7 Detalhes de interface
- Atalhos no desktop: teclas A a E marcam, setas navegam, R marca para revisar.
- Cronômetro visível, discreto, que muda de cor no último minuto previsto.
- Botões grandes no celular; nada essencial só no hover.
- Ao fechar a aba no meio de uma bateria, a bateria em andamento fica salva para retomar.

### 12.8 Testes
- Se houver Python com Playwright (`pip install playwright` e `python -m playwright install chromium`), escrever `ferramentas/testar_app.py` que abre `app/treino.html` via `file://` em 1280×800 e em 390×844 e confere: carga sem erros no console; bateria de 3 questões até o resultado, sem gabarito visível antes do fim; discursiva D01 com contador de linhas e espelho após envio; exportação de progresso; `<title>` neutro.
- Sem Playwright: executar o mesmo roteiro manualmente descrito no `PROGRESSO.md` e pedir ao usuário que abra o arquivo e confirme.

---

## 13. Plano de treino (para o painel)

| Fase | Período no cenário-base | Volume semanal | Marcos |
|---|---|---|---|
| 1. Diagnóstico FGV | 14/12/2026 a 10/1/2027 | 80 a 100 objetivas, 1 discursiva | Simulado 0 com a prova real da CVM 2024 (Analista, Mercado de Capitais) |
| 2. Volume | 11/1 a 28/2/2027 | 120 a 150 objetivas, 2 discursivas | Simulados parciais no fim de janeiro e de fevereiro; D01 a D16 |
| 3. Simulados | 1/3 a 11/4/2027 | 150 objetivas, 3 discursivas | Simulado completo quinzenal em março e semanal em abril; D17 a D32 |
| 4. Reta final | 12/4 a 24/4/2027 | Revisão de erros, lei seca, temas atuais | Último simulado até 7 dias antes da prova |

**Recalibração (Etapa E), com P = data da prova:** fase 4 nas duas semanas antes de P; fase 3 nas seis semanas anteriores; fase 2 do fim da fase 1 até o início da fase 3. Se a fase 2 ficar com menos de 4 semanas, a fase 3 encolhe para 4 semanas. Atualizar `config.json` e o `PROGRESSO.md`.

Metas que o painel acompanha: 80% ou mais nos específicos; 75% ou mais em Português e RLM, nunca abaixo de 60%; até 3 min por questão; discursivas com média de 15/20 na fase 3 e 16/20 na reta final.

---

## 14. Checklist do edital (Etapa E)

1. Número de questões por disciplina, pesos, mínimos por bloco e por disciplina.
2. Discursiva: quantidade, pontos, linhas mínimas e máximas, existência de redação, critérios de língua.
3. Conteúdo programático comparado com a seção 6: tópicos novos, removidos e com redação diferente.
4. Data e turnos da prova; recalcular fases.
5. Regras de eliminação e quantas discursivas são corrigidas por vaga.
6. Atualizar `config.json`, gerar o lote 4, rodar validador e build, gerar o pacote, resumir as mudanças ao usuário.

---

## 15. Modelo de `PROGRESSO.md`

```markdown
# Progresso do banco de questões

Última sessão: AAAA-MM-DD
Próximo passo: <uma linha>

## Etapas
- [ ] Etapa 0 — preparação
- [ ] Etapa 1 — aplicativo
- [ ] Lote 1 — 400 objetivas (A) + D01 a D08
- [ ] Etapa 5 — fichas de provas reais
- [ ] Lote 2 — 600 objetivas + D09 a D16
- [ ] Lote 3 — 600 objetivas + D17 a D32
- [ ] Etapa E — edital
- [ ] Lote 4 — 400 objetivas pelos pesos do edital

## Contagem atual
| Matéria | Lote 1 | Lote 2 | Lote 3 | Lote 4 | A conferir |
|---|---|---|---|---|---|

## Decisões tomadas
- AAAA-MM-DD: <decisão e motivo>

## Pendências de conferência
- <id>: <o que falta conferir>
```

---

## 16. Levar para a Biblioteca online

O usuário tem uma Biblioteca de teoria publicada como página no Claude. Para que o banco também apareça lá (inclusive no celular):

1. Ao fim de cada lote, gerar `saida/pacote-questoes.zip` com `questoes/` (todos os JSON e o `config.json`) e `app/` (`treino.html` e `dados.js`).
2. Avisar o usuário: “Envie `saida/pacote-questoes.zip` para o Claude no chat e peça para integrar o banco à Biblioteca.” No chat, o Claude acrescenta uma aba de questões à Biblioteca usando estes mesmos arquivos.
3. O formato dos JSON é o contrato entre os dois lados: não mudar nomes de campos sem registrar no `CHANGELOG.md` e aumentar `versao` no `config.json`.
