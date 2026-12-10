# Progresso do banco de questões

Última sessão: 2026-12-10
Próximo passo: Etapa E — aguardar a publicação do edital. Quando sair, preencher `config.json` (seção Etapa E) e gerar o Lote 4 (400 objetivas pelos pesos do edital). Enquanto isso, revisar as pendências de conferência e, se houver tempo, catalogar mais provas FGV com RLM (são raras entre as provas de nível superior).

## Etapas
- [x] Etapa 0 — preparação
- [x] Etapa 1 — aplicativo
- [x] Lote 1 — 400 objetivas (A) + D01 a D08
- [x] Etapa 5 — fichas de provas reais (itens 1 a 5 da seção 8.2; 799 fichas)
- [x] Lote 2 — 600 objetivas + D09 a D16
- [x] Lote 3 — 600 objetivas + D17 a D32
- [ ] Etapa E — edital
- [ ] Lote 4 — 400 objetivas pelos pesos do edital

## Contagem atual
| Matéria | Lote 0 (exemplos) | Lote 1 | Lote 2 | Lote 3 | Lote 4 | A conferir |
|---|---|---|---|---|---|---|
| financas | 1 | 72 | 108 | 108 | 0 | 1 |
| macro | 0 | 64 | 96 | 96 | 0 | 1 |
| estatistica | 0 | 52 | 78 | 78 | 0 | 0 |
| cosif | 0 | 46 | 69 | 69 | 0 | 61 |
| direito | 0 | 52 | 78 | 78 | 0 | 48 |
| micro | 0 | 38 | 57 | 57 | 0 | 0 |
| setor-publico | 0 | 26 | 39 | 39 | 0 | 28 |
| portugues | 0 | 30 | 45 | 45 | 0 | 0 |
| rlm | 0 | 20 | 30 | 30 | 0 | 0 |
| Discursivas | D01 | D02 a D08 | D09 a D16 | D17 a D32 | — | 4 |

Validador (`validar.py --calc --estrito`): 0 erros, 1.601 objetivas (lotes 0 a 3) e 32 discursivas; 139 objetivas e 4 discursivas com `conferido: false`. Testes do aplicativo (`ferramentas/testar_app.py`) aprovados em 1280×800 e 390×844; teste extra com o banco real (baterias de Português, RLM, Setor Público e Direito, lista de discursivas) sem erro no console.

## Decisões tomadas
- 2026-12-09: o projeto fica na pasta `banco-questoes/` do repositório `txpes/claude-code`, ao lado dos arquivos do artigo, que não foram tocados. O validador usa essa pasta como raiz.
- 2026-12-09: `reais.json` criado como lista vazia, para o build e o aplicativo já funcionarem antes da Etapa 5.
- 2026-12-09: convenção de exibição do enunciado. Se o enunciado tiver parágrafos separados por linha em branco, a tabela e as afirmativas aparecem antes do último parágrafo, que deve ser o comando ("Está correto o que se afirma em"). Sem linha em branco, a tabela aparece antes do enunciado e as afirmativas depois. Ao gerar questões de `afirmativas`, `vf`, `colunas` e `grafico`, separar o comando final com "\n\n".
- 2026-12-09: afirmativas nos formatos `afirmativas` e `vf` recebem numeração romana automática (I, II, III); não escrever "I." no texto do item. No formato `colunas`, os itens aparecem como escritos (o gerador põe os rótulos das colunas no próprio texto).
- 2026-12-09: discursivas com tabela mostram a tabela depois do primeiro parágrafo do enunciado.
- 2026-12-09: itens de espelho `por_elemento` valem o número lido na descrição ("2,0 cada", "0,5 por elemento"). Campo opcional `valor_elemento` tem precedência. Sem nenhum dos dois, o valor é pontos ÷ número de palavras-chave.
- 2026-12-09: questões em branco contam como erro e vão para a caixa 1 da revisão. Acerto em bateria ou simulado não mexe na caixa.
- 2026-12-09: simulado acaba sozinho quando o tempo total esgota; bateria e revisão continuam e mostram o tempo excedente.
- 2026-12-09: simulado com banco incompleto sai menor, com tempo proporcional ao número de questões; opções de simulado completo, meio e um quarto.
- 2026-12-09: provas reais contam questão anulada como acerto, como na correção oficial.
- 2026-12-09: a sessão em andamento, os rascunhos das discursivas, os filtros e o tema ficam em `bt.cfg`; o histórico de respostas guarda matéria e tópico, para que questões removidas continuem no painel.
- 2026-12-09: Playwright do Python instalado por pip; o teste usa o Chromium do sistema (`/opt/pw-browsers/chromium`) se o próprio Playwright não tiver um navegador. O teste usa um `dados.js` temporário com cópias sintéticas quando o banco tem menos de 3 questões.

- 2026-12-09: questões novas entram por `ferramentas/incluir.py MATERIA LOTE bloco.json`, que numera os ids, completa campos padrão e recusa o bloco inteiro se houver alternativa sem ponto final, comentário ou distrator citando letra, "recentemente", campo desconhecido ou alternativa correta mais de 1,3 vez maior que a maior errada (exceto em `calculo`). `--balancear` troca a posição da correta (só nos formatos correta, incorreta, caso, grafico e lacunas) até cada letra ficar com n/5 ± 1 na matéria.
- 2026-12-09: o Planalto não abre nesta sessão; normas do CMN e do BC são conferidas pela API de normativos do BC. Questões com artigo de lei não conferido saem com `conferido: false`.
- 2026-12-09: revisão independente de Finanças (7 questões) apontou pista de tamanho e um caso com dado ambíguo (FIN-0064, reescrita). A correção de tamanho foi estendida a FIN-0019, 0057, 0063, 0065, 0066, 0069, 0070 e 0072.
- 2026-12-09: revisão independente de Macro (sorteio: 0006, 0008, 0011, 0024, 0048, 0054, 0063) sem erro de gabarito; ajustes de redação em MAC-0006, 0048 e 0054 (unidade do hiato em pontos percentuais).
- 2026-12-09: o formato `calculo` está acima de 35% no lote parcial (Finanças e Macro). Nas matérias seguintes, contas também vão em `caso` e `grafico` com `verificacao`, para o lote fechar abaixo de 35%. Dificuldade: compensar o excesso de nível 2 de Finanças com mais níveis 1 e 3.
- 2026-12-09: revisão independente de Estatística (EST-0009, 0016, 0024, 0035, 0038) sem erro de gabarito; EST-0016 passou a dizer "teste bilateral" (no unilateral a afirmativa III seria discutível); EST-0009 ganhou "utilizando cada distribuição uma única vez".
- 2026-12-09: alternativas numéricas não são postas em ordem crescente. O revisor lembrou que a FGV costuma ordenar, mas a ordem livre permite equilibrar o gabarito; fica para reavaliar no lote 2.
- 2026-12-09: COSIF do lote 1 usa só os dois tópicos A (res-4966 e operacoes-credito, 23 cada), conferidos na API do BC: Resolução CMN 4.966/2021 (redação vigente, com as Resoluções CMN 5.100, 5.146 e 5.244) e Resolução BCB 352/2023 (arts. 76 a 81). Os percentuais do Anexo I da 352 não vêm no texto da API; questões que precisam deles dão o percentual no enunciado ("suponha que...").
- 2026-12-09: revisão independente de COSIF (COS-0017, 0023, 0040, 0042, 0045) sem erro de gabarito; COS-0040 restringiu a contrapartida "conta do ativo" a ativos financeiros (art. 46 manda garantias e compromissos ao passivo); COS-0042 alinhada ao art. 37, § 3º, I ("reconhecimento inicial").
- 2026-12-09: leis federais são conferidas no texto compilado do Senado (LexML), já que o Planalto não abre: LC 179/2021, Leis 13.506/2017, 6.024/1974, 4.595/1964, LC 105/2001, Leis 9.784/1999, 8.112/1990, 8.429/1992 (com a Lei 14.230/2021) e a Constituição. Da Lei 14.133/2021 o Senado só oferece o texto original, sem as alterações posteriores; por isso DIR-0027 a DIR-0039 (licitações) saem com `conferido: false`.
- 2026-12-09: revisão independente de Direito (sorteio de 5) apontou falhas que foram corrigidas: DIR-0010 passou a dizer "infração não enquadrada como grave nos termos do art. 4º" (base legal arts. 4º, 5º e 9º da Lei 13.506); DIR-0026 virou caso de inassiduidade habitual (70 faltas interpoladas em 12 meses, arts. 132, III, 139 e 142, I, § 1º da Lei 8.112); DIR-0042 trocou a alternativa B por "multa civil equivalente ao valor do dano" (art. 12, II, da Lei 8.429); o comentário de DIR-0004 passou a citar o art. 10 da Lei 4.595.
- 2026-12-09: Micro do lote 1 cobre os seis tópicos A (consumidor 7, estruturas de mercado 7, jogos 6, falhas e regulação 6, informação assimétrica 6, incerteza 6); 18 das 38 têm `verificacao` (11 no formato `calculo`), um pouco acima dos 35% de cálculo previstos; Setor Público e Português compensam no lote. Temas atuais da seção 7 usados: caso Master/FGC (risco moral) e Pix (efeitos de rede, BC regulador e operador).

- 2026-12-09: revisão independente de Micro (MIC-0005, 0007, 0027, 0028) sem erro de gabarito. Ajustes: MIC-0027 tirou palavras absolutas dos distratores, que denunciavam a correta; MIC-0028 teve a alternativa correta e o comentário reescritos (o depositante é atraído pela taxa alta sem olhar o risco); MIC-0007 restringiu a afirmativa II à demanda linear; MIC-0005 ganhou verificação por otimização numérica.
- 2026-12-09: Setor Público do lote 1 tem 13 questões de tributação e reforma e 13 de orçamento, LRF e arcabouço; 4 com conta (15%). LRF conferida no texto compilado do Senado, já com a LC 224/2025. LC 200/2023 conferida no texto original e na LC 211/2024, que incluiu os arts. 5º-A, 6º-A e 6º-B. Na reforma tributária, os fatos vêm da seção 7 e a base legal cita EC 132/2023 e LC 214/2025 sem artigo.
- 2026-12-09: revisão independente de Setor Público (SPU-0007, 0022, 0024) sem erro de gabarito. Ajustes: base legal de SPU-0007; afirmativa III de SPU-0007 sem "de uma vez", que era pista; o comentário de distrator de SPU-0024 cita a ADI 2.238; alternativa errada de SPU-0022 alongada. `base_legal` passou a ser sempre lista.
- 2026-12-09: Português usa 10 textos autorais (T001 a T010), de 140 a 200 palavras, com 3 questões cada. Revisão independente (POR-0010, 0018, 0026) sem erro de gabarito; POR-0026 trocou "os itens já contêm vírgulas" por "alguns dos quais já contêm", e POR-0010 tirou a menção ao Pix, que não está no texto; no T004, "barraca" virou "banca".
- 2026-12-09: RLM tem 13 das 20 questões com verificação (65%). Revisão independente (RLM-0006, 0008, 0014) sem erro de gabarito; os distratores de RLM-0006 passaram a explicar o caminho do erro. RLM-0009 escreve as operações de conjuntos por extenso, porque o validador normaliza os símbolos ∪ e ∩ e acusava alternativas repetidas.
- 2026-12-09: discursivas D02 a D08 escritas com os fatos da seção 7; D03 e D06 usam economias fictícias, para não depender de números não conferidos. Revisão independente de D06 e D08 sem erro técnico; ajustes: índice de tempo na equação da dívida e palavras-chave alternativas em D06; descrição da esterilização em D08 (redução do estoque de compromissadas) e subitem (b) mais preciso.
- 2026-12-09: o teste do aplicativo passou a montar um banco de teste só com o exemplo do lote 0 e cópias, porque as checagens supunham um banco sem Português; com o banco real, ele falhava sem haver defeito no aplicativo.
- 2026-12-09: fechamento do lote 1 com `validar.py --calc --estrito` sem erros; pacote em `saida/pacote-questoes.zip`.
- 2026-12-09 (Etapa 5): fichas só com metadados e link do caderno oficial; nenhum enunciado copiado. Gabaritos tirados dos gabaritos definitivos da FGV (links em `config.json`, `provas_reais`); “*” virou `"anulada"`.
- 2026-12-09 (Etapa 5): CVM 2024 Analista Perfil 4, tipo 1: manhã 40 + tarde 70 fichas (anuladas: tarde 23 e 67). Os cadernos de Inspetor Perfis 1 e 2 (tipo 1) são idênticos ao do Analista Perfil 4, com o mesmo gabarito; não foram duplicados, e o cargo da ficha vale para os três.
- 2026-12-09 (Etapa 5): CVM 2024 Perfis 6 e 7: a manhã é a mesma prova de básicos do Perfil 4 (já catalogada). A tarde do Perfil 6 não tem Estatística; do Perfil 7 entraram só as questões 46 a 60 (Estatística; 57 anulada). Português e RLM desses perfis já estão nas fichas da manhã.
- 2026-12-09 (Etapa 5): Receita Federal 2022, Auditor-Fiscal, tipo 1: manhã 80 + tarde 60 (anuladas: manhã 21 e 22; tarde 49 e 56).
- 2026-12-09 (Etapa 5): Senado 2022, Consultor Legislativo, tipo 1, prova objetiva única (turno “único”), 100 questões por especialidade: Política Econômica e Finanças Públicas, Políticas Microeconômicas e Economia do Trabalho, Renda e Previdência. As questões 1 a 70 são comuns; o caderno de Economia do Trabalho troca a ordem de 7 a 9 e de 31 a 35, e o mapeamento de tópicos acompanha essa troca (as anulações batem entre os cadernos).
- 2026-12-09 (Etapa 5): questões fora do mapa da seção 6 (inglês, mercado de capitais, contabilidade, tributário, aduaneiro, ciência política, previdência, economia do trabalho etc.) usam `materia: "outras"` e `topico: "outras/<tema>"`; o aplicativo agrupa essas questões como “Outras disciplinas” na nota da folha de respostas.
- 2026-12-09 (Etapa 5): item 5 da seção 8.2 (outras provas FGV com Português e RLM) fica para depois do Lote 2, entre lotes; o banco já tem 3 provas de básicos FGV catalogadas para treino de Português e RLM.
- 2026-12-10 (Lote 2): os 30% de tópicos B (180 questões) ficam nas matérias que têm tópicos B: Macro 32 (contas nacionais e BP 16, crescimento e ciclos 16), Micro 22 (firma 11, equilíbrio geral 11), Setor Público 16 (economia brasileira), Estatística 32 (painel/MLE/escolha 16, amostragem e índices 16), COSIF 54 (estrutura 14, TVM/derivativos/câmbio 14, PR e consolidação 13, controles e auditoria 13), Direito 24 (constituição econômica). Finanças, Português e RLM só têm tópicos A.
- 2026-12-10 (Lote 2): criado `ferramentas/ordenar.py`, que põe em ordem crescente ou decrescente as alternativas numéricas das questões de cálculo de um lote (a ordem é escolhida para equilibrar letras). A revisão de Finanças apontou como pista a correta fora da sequência numérica; no lote 1 as alternativas estão todas embaralhadas, sem esse padrão.
- 2026-12-10 (Lote 2): verificação nova nas questões de lacunas: a alternativa correta não pode ser a única "combinação modal" (o termo mais frequente em cada lacuna). Cinco casos do lote 2 foram corrigidos.
- 2026-12-10 (Lote 2): revisão independente de Finanças (11 questões) e Macro (10) sem erro de gabarito; ajustes em FIN-0091, 0105, 0118, 0152 (arredondamento de 1.474.000), 0168 e MAC-0067, 0081, 0132, 0140.
- 2026-12-10 (Lote 2): COSIF com 69 questões (pr-consolidacao 13, controles-auditoria 13, estrutura-cosif 14, tvm 14, res-4966 8, operacoes-credito 7). Conferidas na API do BC as Resoluções CMN 4.955, 4.958, 4.950 e 4.968 e a 4.910; a Resolução CMN 4.818 não está disponível na API. NBC TA e os conceitos gerais de COSIF e TVM saem com `conferido: false`. Na revisão, nenhum gabarito estava errado; foram corrigidas COS-0047 (arredondamento), COS-0057, COS-0066, COS-0101 e COS-0106.
- 2026-12-10 (Lote 2): Direito com 78 questões (constituição econômica 24, normas do SFN 14, administrativo geral 13, improbidade 13 e licitações 14). As de licitações têm `conferido: false`. As questões sobre a PEC 65/2023 (DIR-0074, DIR-0075) são `tema_atual`, com a situação em junho de 2026, sem tratá-la como aprovada. Na revisão, nenhum gabarito estava errado; foram ajustadas DIR-0074, DIR-0076, DIR-0126 e DIR-0130.
- 2026-12-10 (Lote 2): Micro com 57 questões (firma 11 e equilíbrio geral 11, ambos B, e 35 A), 20 de cálculo. Na revisão, nenhum gabarito estava errado; foram ajustadas MIC-0044, 0051, 0052, 0063, 0081, 0088 e 0092.
- 2026-12-10 (Lote 2): Setor Público com 39 questões (economia brasileira 16, todas B; orçamento 11; tributação e reforma 12).
  - Lei 4.320/1964 (arts. 36, 41, 42, 44, 58, 60, 63 e 64), CF 165/167 e LC 214/2025 (arts. 125, 128, 133 e 146) conferidas no texto do Senado.
  - Os fatos históricos de economia brasileira têm `conferido: false`.
  - Na revisão, nenhum gabarito estava errado; foram ajustadas SPU-0056 (alternativa e distrator da curva de Laffer), SPU-0064 (a redução de 60% vale só para os serviços listados em anexo; alíquota zero só para os medicamentos do Anexo XIV) e SPU-0047.
- 2026-12-10 (Lote 2): Português com 45 questões sobre 12 textos novos. Na revisão, nenhum gabarito estava errado; foram ajustados distratores de POR-0063 e POR-0066, e POR-0068 passou a citar o texto.
- 2026-12-10 (Lote 2): RLM com 30 questões, 18 de cálculo (60%). Na revisão, nenhum gabarito estava errado; foram corrigidos distratores de RLM-0038 e RLM-0039 e o campo `verificacao` dessas questões.
- 2026-12-10 (Lote 2): a dificuldade fechou em 24/58/17, com o nível 2 acima dos 50% previstos. Finanças e Macro saíram concentradas no nível 2, e as matérias seguintes compensaram só em parte. No lote 3, a meta é gerar pelo menos 30% de nível 1 e 20% de nível 3 em cada matéria.
- 2026-12-10 (Lote 2): as discursivas D09, D11 e D14 são `tema_atual` (data de corte 2026-12) e usam só os fatos da seção 7. D10 e D16 têm `verificacao`.
- 2026-12-10: criado o `CHANGELOG.md`, com um registro por lote, porque não tinha sido criado no lote 1.

- 2026-12-10 (Lote 3): os tópicos B somam 125 questões (21%), abaixo dos 30% previstos. Finanças, Português e RLM não têm tópicos B, e o COSIF do lote 2 já tinha concentrado 54 questões B. Nos lotes 2 e 3 somados, a fatia B é de 25%. Decidiu-se não refazer questões A já revisadas.
- 2026-12-10 (Lote 3): a Resolução CMN 5.346, de 19/11/2026, prorrogou até 31/12/2027 a faculdade do art. 71-A da Resolução 4.966; antes, pela Resolução 5.146, o prazo era 31/12/2026. COS-0125 passou a descrever a situação em dezembro de 2026 (`data_corte` 2026-12) e cita as duas normas.
- 2026-12-10 (Lote 3): Estatística ficou com 51% de cálculo no primeiro rascunho; 9 questões viraram `caso`, e a matéria fechou com 31 de 78 (40%). Na revisão, nenhum gabarito estava errado; foram ajustadas EST-0174, 0188, 0192 (Paasche refeito) e 0199.
- 2026-12-10 (Lote 3): COSIF com 69 questões (res-4966 24, operações de crédito 24, tópicos B 21) e 23 de cálculo. Base conferida na API do BC: Resolução CMN 4.966 (arts. 9 a 71-A) e Resolução BCB 352 (arts. 76 a 81). Dez questões passaram do nível 2 ao 1. Na revisão, o único gabarito problemático foi o de COS-0125 (prazo do art. 71-A); também foram ajustadas COS-0116, 0157 e 0166.
- 2026-12-10 (Lote 3): Direito com 78 questões (constituição econômica 24, SFN 14, administrativo 13, licitações 14, improbidade 13). As de licitações têm `conferido: false`. Na revisão, nenhum gabarito estava errado; foram ajustadas DIR-0137, 0141, 0163, 0176, 0177 (combinação modal) e 0190. Distratores genéricos ("Errado.") foram trocados por "Não corresponde ao texto legal."
- 2026-12-10 (Lote 3): Micro com 57 questões (firma 9 e equilíbrio geral 8, ambos B) e 23 de cálculo. Na revisão, nenhum gabarito estava errado; foram ajustadas MIC-0107, 0119, 0125 e 0141.
- 2026-12-10 (Lote 3): Setor Público com 39 questões (economia brasileira 12, B) e 7 de cálculo. Conferidos a LC 214/2025 (arts. 31, 47, 57, 343, 344, 346 e 348), a LC 200/2023 e a LRF. Na revisão, nenhum gabarito estava errado; foram ajustadas SPU-0072 (base legal), 0081 e 0096.
- 2026-12-10 (Lote 3): Português com 45 questões sobre 9 textos novos (T023 a T031). Na revisão, nenhum gabarito estava errado; foram corrigidos os comentários de POR-0099 (ênclise com o atrator "porque") e POR-0120 (mesóclise ou próclise com sujeito expresso), além de POR-0110 (tópico) e POR-0112.
- 2026-12-10 (Lote 3): RLM com 30 questões, 18 de cálculo (60%). Como `ordenar.py` fixa a posição da correta nas questões de cálculo, os valores dos distratores foram trocados para equilibrar as letras (6 por letra). Na revisão, nenhum gabarito estava errado; foram corrigidos distratores de RLM-0057, 0067 e 0074.
- 2026-12-10 (Lote 3): discursivas D17 a D32.
  - D17, D18, D25 e D26 têm `verificacao`. A revisão independente de D17, D26 e D28 não achou erro de cálculo; D28 foi ajustada (o art. 38, § 7º, não traz presunção refutável; provisão do terceiro estágio; provisão de VORA no resultado) e D17 ganhou as zonas do backtesting com seus efeitos sobre o capital.
  - D21 (criptoativos e Drex), D22 (risco cibernético), D23 (risco climático) e D32 (Lei 14.133) saem com `conferido: false`, por tratarem de normas ou fatos não conferidos no texto oficial nesta sessão.
  - D20 e D30 foram conferidas na Lei 6.024 (arts. 4º e 36) e na Lei 13.506 (arts. 5º, 11, 14 e 30). D31 foi conferida na Lei 8.429 (arts. 12 e 17-B). D28 foi conferida na Resolução 4.966 (art. 38, § 7º: atraso de 30 dias) e D19 na Resolução 4.958 (arts. 8º e seguintes).

- 2026-12-10 (Etapa 5, item 5): em 10/12/2026 o edital ainda não tinha saído (a FGV foi contratada em 18/11/2026, e a publicação está prevista até 30/12/2026). Por isso, o item 5 da seção 8.2 foi feito antes da Etapa E. Entraram 234 fichas novas:
  - TCE-TO 2022, Auditor de Controle Externo - Ciências Econômicas: prova inteira, 70 questões (31 anulada). As questões 31 a 70 são de economia, finanças públicas e auditoria.
  - TRT-13 2022, Analista Judiciário - Estatística: prova inteira, 70 questões (20 anulada). Tem Português, RLM e 40 de Estatística.
  - ALEMA 2023, Técnico de Gestão Administrativa - Economista: prova inteira, 60 questões. Tem Português (1 a 20) e economia, estatística e matemática financeira (31 a 60).
  - CGM-RJ 2023, Contador: só as questões 1 a 20, Português e Matemática Financeira (18 anulada).
  - CGE-SC 2022, Auditor do Estado - Administração (manhã): só as questões 1 a 14, de Português.
  - Os tópicos foram atribuídos pelo início do enunciado, sem leitura completa. Tópicos fora do mapa entram como `outras/` (atualidades, informática, estatística multivariada, metodologia econômica).
  - Entre as provas de nível superior da FGV, poucas têm RLM: das cinco catalogadas, só a do TRT-13 tem. Os links dos gabaritos estão em `config.json`, em `provas_reais`.

## Pendências de conferência
- DIR-0027 a DIR-0039, as licitações do lote 2 e do lote 3 e D32 (Lei 14.133/2021): conferir artigos na redação vigente quando o Planalto ou outro texto compilado atualizado estiver acessível.
- 2026-12-10: Estatística do lote 2 com 78 questões (46 A, 32 B), 31 de cálculo (40%), letras 15 a 16 cada. Revisão independente de 8: nenhum gabarito errado; corrigidos distratores (EST-0056, EST-0097, EST-0110) e pistas (EST-0063, EST-0068, EST-0076).
