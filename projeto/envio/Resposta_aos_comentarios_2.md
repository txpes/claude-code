# Resposta aos comentários de 28 de novembro

Thomás Lopes

Dezembro de 2026

Sigo a ordem do e-mail. As referências a seções e tabelas são da versão 7 do artigo, que vai junto. Como entraram três tabelas novas no corpo, as tabelas a partir da antiga Tabela 10 foram renumeradas; as do apêndice mantêm a numeração.

Antes dos itens, um esclarecimento que vale para todas as análises novas. Elas usam as mesmas predições fora da amostra do artigo, na atribuição de referência, e os intervalos vêm do bootstrap agrupado por firma com essas predições fixas: cada réplica sorteia firmas e recalcula as AUCs, sem reestimar os modelos. Deixei isso explícito também na §4.4, como sugerido.

## 1. Horizonte e calendário

Concordo com a leitura da análise de dois anos. O texto agora a apresenta como a estimativa da entrada no segundo ano entre as firmas que passaram pelo primeiro sem se tornar vulneráveis (§4.3 e §6.3).

Fiz também a análise de entrada em até dois anos entre todas as firmas saudáveis em t. O evento é a entrada em t + 1 ou, para quem não entra em t + 1, a entrada em t + 2, e limitei os exercícios a 2023 para que o desfecho seja sempre observável. Quanto às saídas do painel, 148 observações são de firmas que não entram em t + 1 e saem antes de t + 2, e o desfecho delas é desconhecido. Essas ficaram de fora; tratá-las como não evento não muda nenhuma comparação. Ficam 4.436 observações, 271 entradas e 632 firmas. O PCA alcança 0,704, contra 0,798 da cobertura de juros, 0,808 do ROA e 0,817 das árvores, e todas essas diferenças resistem a Bonferroni. O modelo de Brito e Assaf Neto, com 0,716, não se distingue do PCA. Sem condicionar ao primeiro ano, portanto, a rejeição de H2 também vale em dois anos (§6.3 e Tabela 10).

Há uma ressalva, que coloquei no texto. Das 271 entradas, 141 acontecem já em t + 1, e essa análise carrega parte da sobreposição mecânica do horizonte de um ano. Separando por tipo, o padrão é o mesmo: nas 115 entradas só por EBITDA, a cobertura supera o PCA por 0,236 [+0,171; +0,303], enquanto nas 95 só por patrimônio negativo e nas 21 só por recuperação judicial as diferenças são de −0,013 e −0,006, com intervalos que contêm o zero.

Sobre o calendário, consegui recuperar as datas das 20 entradas que envolvem recuperação judicial, 11 só por recuperação e 9 que também atendem a um critério contábil. Comparei a data do primeiro documento da recuperação com a data em que a primeira versão da DFP de t foi entregue à CVM. Em 4 casos, 2 deles só por recuperação, o documento é anterior à divulgação das demonstrações. Em 3 das 20, o primeiro documento disponível já trata do andamento do processo, e a data registrada é posterior ao ajuizamento, de modo que ali a comparação é só um limite. Por isso rodei as duas sensibilidades. Excluindo as 20 entradas, o PCA fica em 0,744 e a cobertura em 0,898; excluindo só as 4, em 0,758 e 0,893. Em nenhum dos casos a desvantagem do PCA diminui (§4.6, §6.8 e segunda linha da Tabela A.5).

## 2. Contribuição de cada tipo de entrada para a diferença de AUC

A decomposição confirma a conta do e-mail. Separei as entradas em sete grupos mutuamente exclusivos (os três critérios isolados e as quatro combinações entre eles), com os modelos e o grupo de não eventos fixos. A contribuição de cada grupo é a sua participação nas entradas multiplicada pela diferença de AUC entre a cobertura e o PCA no grupo, e as contribuições somam exatamente a diferença agregada. Os números principais são estes:

| Horizonte | Grupo | Contribuição | IC 95% |
|---|---|---|---|
| Um ano | 66 entradas só por EBITDA | +0,145 | [+0,101; +0,188] |
| Um ano | Demais seis grupos | −0,014 | [−0,037; +0,009] |
| Um ano | Diferença agregada (149 entradas) | +0,131 | [+0,079; +0,177] |
| Dois anos | 52 entradas só por EBITDA | +0,060 | [+0,023; +0,098] |
| Dois anos | Demais seis grupos | −0,005 | — |
| Dois anos | Diferença agregada (126 entradas) | +0,055 | [+0,010; +0,104] |

Nenhum dos outros grupos tem contribuição positiva distinguível de zero. No artigo, a Tabela 14 traz os sete grupos nos dois horizontes, com o número de entradas, a participação e a AUC de cada modelo no grupo. Segui a sugestão de levar a decomposição para o centro do argumento: ela está na §6.5, e a introdução e a conclusão passaram a se apoiar nela. No texto, ela aparece como complemento da Tabela A.4, em que a mudança no desfecho leva à reestimação dos modelos.

## 3. Persistência do EBITDA negativo

Restringi a amostra às 307 observações, de 179 firmas, com EBITDA negativo em t. O evento é um segundo exercício de EBITDA negativo, isto é, a entrada pelo critério de EBITDA em t + 1, e são 82 entradas, de 72 firmas. Nesse grupo, o PCA tem AUC de 0,473, a cobertura de juros 0,554 e o ROA 0,490. A diferença da cobertura para o PCA é de +0,082, com intervalo de −0,002 a +0,172, e a do ROA é de +0,017 [−0,038; +0,072]. Incluí também o PLS (0,527) e as árvores (0,580), que são os únicos a superar o PCA com intervalo que exclui o zero. Quando o evento se limita às 66 entradas só por EBITDA, a cobertura chega a 0,592, o valor citado no e-mail, e o PCA a 0,401.

A leitura que coloquei no texto é que, uma vez observado o primeiro exercício de EBITDA negativo, nenhum indicador antecipa bem o segundo. A vantagem da cobertura no horizonte de um ano vem principalmente de identificar as firmas que já estão com EBITDA negativo (§6.5 e Tabela 15).

## 4. Métricas operacionais

A conta do e-mail está certa, e o problema era de exposição. A coluna de decisão líquida não usava o limiar de 80% de sensibilidade das outras colunas, e sim o limiar de probabilidade de 1/11, que corresponde à razão de custo de dez para um. A fórmula é VP/N − (FP/N) × pt/(1 − pt), com pt = 1/11. São sinalizados os firma-anos com probabilidade prevista de pelo menos 1/11, e o cálculo é feito sobre as predições fora da amostra de todas as partições reunidas. Nesse limiar, o PCA tem +0,003. No limiar de 80% de sensibilidade, o valor seria −0,018, como no e-mail, e o da cobertura de juros, +0,007. Isso não estava escrito em lugar nenhum. Agora a fórmula, o limiar e a agregação estão na nota da tabela e na §6.7, com os dois valores.

A tabela, que passou a ser a Tabela 18, ganhou as duas colunas pedidas: a sensibilidade observada no teste, que fica entre 0,785 e 0,819, e o intercepto de calibração.

## 5. Ajustes pontuais

As 44 saídas por dificuldade financeira são as 28 recuperações judiciais, as 12 falências ou liquidações e mais 4 cancelamentos de ofício que estavam contados entre os outros motivos. A §6.8 agora explica a diferença para as 40.

Na amplitude, o erro foi meu. O intervalo de −0,089 a +0,110 tem amplitude de 0,199; o valor de 0,116 tinha saído de um cálculo sobre as 20 entradas com recuperação judicial, e não sobre as 11 exclusivas. Corrigi o código e o texto (§6.5).

A frase sobre Brito e Assaf Neto foi reescrita. O PCA supera a liquidez corrente e a alavancagem, com diferenças significativas, e fica à frente de Brito e Assaf Neto sem significância (§6.3).

O bootstrap com predições fixas está explicado no início deste documento e na §4.4.

## 6. Título, resumo e conclusão

O título passou a ser “Três rotas para a vulnerabilidade: alcance e limites de um indicador sintético de fragilidade financeira em companhias abertas brasileiras (2010-2025)”. O resumo e a conclusão identificam o critério como “EBITDA negativo por dois exercícios consecutivos”. Também tirei as menções a empate ou a desempenho equivalente nos grupos de patrimônio negativo e de recuperação judicial. O texto diz que nenhuma diferença é distinguível, mas que, com 51 e 11 entradas exclusivas, os intervalos ainda admitem diferenças relevantes nas duas direções.

## 7. Texto principal e apêndice

Deixei as três tabelas novas no corpo: a decomposição (Tabela 14), por ser agora o centro do argumento, a persistência do EBITDA negativo (Tabela 15) e a entrada em até dois anos (Tabela 10). Se for preciso enxugar, minha sugestão é levar para o apêndice a Tabela 12, com os tipos de entrada não exclusivos, já que a decomposição e os subconjuntos puros da Tabela 13 cobrem o mesmo ponto com mais precisão. Posso ajustar essa divisão conforme a opinião do prof. Carlos.
