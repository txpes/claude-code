# Resposta aos comentários do orientador, segunda rodada

Thomas G. M. Lopes · novembro de 2026 · artigo: versão 7

Este documento segue a ordem do e-mail de 28 de novembro. Para cada ponto, indica o que foi feito, o resultado e onde está no texto. As seções, tabelas e figuras citadas são as da versão 7. Com as três tabelas novas, a numeração das tabelas do corpo a partir da antiga Tabela 10 mudou; as do apêndice mantêm a numeração.

Todas as análises novas usam as mesmas predições fora da amostra do artigo, na atribuição de referência. Os intervalos vêm do bootstrap agrupado por firma, que mantém essas predições fixas: cada réplica reamostra firmas e recalcula as áreas sob a curva, sem reestimar os modelos. Isso agora está dito na §4.4.

## 1. Horizonte e calendário da previsão

- **Horizonte de dois anos como entrada no segundo ano.** O texto passou a descrever essa análise como a estimativa da entrada no segundo ano entre as firmas que passaram pelo primeiro sem se tornar vulneráveis. *Onde: §4.3 e §6.3.*
- **Entrada em até dois anos entre todas as firmas saudáveis em t.** A análise foi feita:
  - o evento é a entrada em t + 1 ou, para quem não entra em t + 1, em t + 2;
  - os exercícios vão até 2023, para que todo desfecho seja observável;
  - as 148 observações de firmas que não entram em t + 1 e saem do painel antes de t + 2 têm desfecho desconhecido e são excluídas;
  - tratá-las como não evento não altera nenhuma comparação.

  Com 4.436 observações, 271 entradas e 632 firmas, o escore alcança 0,704, contra 0,798 da cobertura de juros, 0,808 do ROA e 0,817 das árvores. Todas essas diferenças resistem a Bonferroni. Brito e Assaf Neto, com 0,716, não se distingue do escore. Sem o condicionamento ao primeiro ano, a rejeição de H2 vale também em dois anos.

  Uma ressalva está no texto: 141 das 271 entradas ocorrem já em t + 1, de modo que essa análise herda parte da sobreposição mecânica do horizonte de um ano. Por tipo, o padrão se repete:
  - 115 entradas só por EBITDA: a cobertura supera o escore por 0,236 [+0,171; +0,303];
  - 95 só por patrimônio negativo e 21 só por recuperação judicial: −0,013 e −0,006, com intervalos que contêm o zero.

  *Onde: §6.3 e Tabela 10.*
- **Calendário das 20 entradas que envolvem recuperação judicial.** Recuperei as datas das 20:
  - 11 entram só por recuperação e 9 também por critério contábil;
  - comparei a data do primeiro documento da recuperação com a data de entrega da primeira versão da DFP de t à CVM;
  - em 4 delas, 2 só por recuperação, o documento é anterior à divulgação das demonstrações.

  Em 3 das 20, o primeiro documento disponível trata do andamento do processo, e a data registrada é posterior ao ajuizamento; para essas, a comparação é apenas um limite.

  Sem as 20 entradas, o escore fica em 0,744 e a cobertura em 0,898. Sem só as 4, fica em 0,758 e 0,893. A desvantagem do escore não diminui em nenhum caso. *Onde: §4.6, §6.8 e Tabela A.5, segunda linha.*

## 2. Contribuição de cada tipo de entrada para a diferença de AUC

Esta é a análise priorizada no e-mail, e ela confirma a conta feita lá. A diferença agregada entre a cobertura de juros e o escore foi decomposta em sete grupos mutuamente exclusivos: os três critérios isolados e as quatro combinações de sobreposição. Os modelos e o grupo de não eventos ficam fixos.

| Horizonte | Grupo | Contribuição | IC 95% |
|---|---|---|---|
| Um ano | 66 entradas só por EBITDA | +0,145 | [+0,101; +0,188] |
| Um ano | Os outros seis grupos, somados | −0,014 | [−0,037; +0,009] |
| Um ano | Diferença agregada (149 entradas) | +0,131 | [+0,079; +0,177] |
| Dois anos | 52 entradas só por EBITDA | +0,060 | [+0,023; +0,098] |
| Dois anos | Os outros seis grupos, somados | −0,005 | — |
| Dois anos | Diferença agregada (126 entradas) | +0,055 | [+0,010; +0,104] |

Nenhum dos outros grupos tem contribuição positiva distinguível de zero. A tabela traz os sete grupos em cada horizonte, com o número de entradas, a participação e a AUC de cada modelo no grupo. O texto apresenta a decomposição como complemento da Tabela A.4, que reestima os modelos. *Onde: §6.5 e Tabela 14; também na introdução e na conclusão.*

## 3. Persistência do EBITDA negativo

Entre as 307 observações, de 179 firmas, com EBITDA negativo em t, o evento é um segundo exercício de EBITDA negativo, isto é, a entrada pelo critério de EBITDA em t + 1. São 82 entradas, de 72 firmas.

| Escore ou métrica | AUC | Diferença para o escore | IC 95% |
|---|---|---|---|
| Componentes principais | 0,473 | — | — |
| Cobertura de juros | 0,554 | +0,082 | [−0,002; +0,172] |
| Retorno sobre ativos | 0,490 | +0,017 | [−0,038; +0,072] |
| Mínimos quadrados parciais | 0,527 | +0,054 | [+0,005; +0,105] |
| Árvores impulsionadas | 0,580 | +0,107 | [+0,023; +0,193] |

Restrito às 66 entradas só por EBITDA, a cobertura alcança 0,592 e o escore 0,401. Uma vez observado o primeiro exercício de EBITDA negativo, nenhum indicador antecipa bem o segundo. A vantagem da cobertura em um ano vem sobretudo de identificar quem já tem EBITDA negativo. *Onde: §6.5 e Tabela 15.*

## 4. Métricas operacionais

- **Decisão líquida: a conta do e-mail está certa.** A coluna usava outro limiar, e isso não estava explícito:
  - fórmula: VP/N − (FP/N) × pt/(1 − pt), com pt = 1/11;
  - sinaliza os firma-anos com probabilidade prevista de pelo menos 1/11, e não usa o limiar de 80% de sensibilidade das demais colunas;
  - é calculada sobre as predições fora da amostra de todas as partições reunidas.

  Nesse limiar, o valor é de +0,003 para o escore. No limiar de 80% de sensibilidade, seria de −0,018 para o escore, como no cálculo do e-mail, e de +0,007 para a cobertura de juros. A fórmula, o limiar e a agregação agora estão na nota da tabela e no texto, com os dois valores. *Onde: §6.7 e Tabela 18.*
- **Colunas novas.** A tabela ganhou a sensibilidade observada no teste (de 0,785 a 0,819) e o intercepto de calibração. *Onde: Tabela 18.*

## Ajustes pontuais

- **44 contra 40 saídas.** As 44 saídas associadas a dificuldade financeira somam as 28 recuperações judiciais, as 12 falências ou liquidações e 4 cancelamentos de ofício, classificados entre os outros motivos. O texto agora diz isso. *Onde: §6.8.*
- **Amplitude do intervalo.** A observação procede: o intervalo de −0,089 a +0,110 tem amplitude de 0,199. O valor de 0,116 tinha sido calculado sobre todas as 20 entradas com recuperação judicial, e não sobre as 11 exclusivas. O código e o texto foram corrigidos. *Onde: §6.5.*
- **Brito e Assaf Neto.** A frase foi reescrita: o escore supera a liquidez corrente e a alavancagem, com diferenças significativas, e fica à frente do modelo de Brito e Assaf Neto sem significância. *Onde: §6.3.*
- **Bootstrap com predições fixas.** Explicitado no início deste documento e na §4.4.

## Título, resumo e conclusão

- **Título:** "Três rotas para a vulnerabilidade: alcance e limites de um indicador sintético de fragilidade financeira em companhias abertas brasileiras (2010-2025)".
- **Critério de EBITDA:** o resumo e a conclusão usam "EBITDA negativo por dois exercícios consecutivos".
- **Sem "empate" nos grupos menores:** o texto não fala mais em empate nem em desempenho equivalente nos grupos de patrimônio negativo e recuperação judicial. Diz que nenhuma diferença é distinguível, mas que, com 51 e 11 entradas exclusivas, os intervalos ainda admitem diferenças relevantes nas duas direções. *Onde: resumo, introdução, §6.5 e conclusão.*

## Texto principal e apêndice

As três tabelas novas estão no corpo:
- a decomposição (Tabela 14), por ser o centro do argumento;
- a persistência do EBITDA negativo (Tabela 15);
- a entrada em até dois anos (Tabela 10).

O que vai para o apêndice fica para decidir com o prof. Carlos, como sugerido no e-mail. Uma possibilidade é levar ao apêndice a Tabela 12, que traz os tipos não exclusivos, já que a decomposição e os subconjuntos puros cobrem o mesmo ponto com mais precisão.
