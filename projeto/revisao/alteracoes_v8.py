"""Monta alteracoes_v8.json: terceira rodada do orientador (e-mail de 15/12/2026), aplicada sobre a v7.

Não há números novos. O que muda:
  - a Tabela 12 (tipos de entrada não exclusivos) vai para o apêndice como Tabela A.7; o corpo passa a apoiar-se nos
    subconjuntos puros e na decomposição, e as tabelas seguintes do corpo são renumeradas;
  - o resumo, o abstract, a introdução e a conclusão dizem que a decomposição se refere à diferença entre a cobertura de
    juros e o escore sintético;
  - toda passagem distingue a entrada no segundo ano, condicionada à passagem pelo primeiro, da entrada em até dois anos,
    entre as firmas fora da vulnerabilidade em t; tabelas e figuras usam o rótulo "Entrada no segundo ano";
  - a nota da Tabela 18 (17 na v8) explica a razão de custos de dez para um e diz a que limiar se refere o valor
    preditivo negativo (o de 80% de sensibilidade, conforme 14_metricas_calibradas.py).

Uso: python alteracoes_v8.py  (grava alteracoes_v8.json ao lado)"""
import json, os

A_ = []
add = lambda **k: A_.append(k)
SEG = 'Entrada no segundo ano'

# ------------------------------------------------------------------ resumo e abstract (limite de 250 palavras)
RESUMO = [
    ('Investiga-se se reunir vários indicadores contábeis em um único índice',
     'Investiga-se se reunir indicadores contábeis em um único índice'),
    ('melhor do que os indicadores mais informativos usados isoladamente.',
     'melhor do que os indicadores isolados mais informativos.'),
    ('Uma análise exploratória, feita depois desse teste, separa as dificuldades',
     'Uma análise exploratória posterior separa as dificuldades'),
    ('e mede quanto cada um responde pela diferença de desempenho.',
     'e mede quanto cada um responde pela vantagem da cobertura de juros sobre o índice.'),
    ('Os dados reúnem as demonstrações anuais de 727 companhias registradas na Comissão de Valores Mobiliários, de 2010 a 2025, e oito indicadores',
     'Os dados cobrem 727 companhias registradas na Comissão de Valores Mobiliários, de 2010 a 2025, com oito indicadores anuais'),
    ('O índice não supera os melhores indicadores isolados, e a diferença vem inteiramente das empresas do primeiro tipo',
     'O índice não supera os melhores indicadores isolados, e a vantagem da cobertura de juros vem inteiramente das empresas do primeiro tipo'),
]
ABSTRACT = [
    ('whether combining several accounting indicators into a single financial fragility index',
     'whether combining accounting indicators into a single financial fragility index'),
    ('better than the most informative indicators used individually.',
     'better than the most informative individual indicators.'),
    ('An exploratory analysis, carried out after this test, separates the difficulties',
     'A subsequent exploratory analysis separates the difficulties'),
    ('and measures how much each one accounts for the performance gap.',
     'and measures how much each one accounts for the advantage of interest coverage over the index.'),
    ('The data comprise the annual statements of 727 companies registered with the Brazilian Securities and Exchange Commission, from 2010 to 2025, and eight indicators',
     'The data cover 727 companies registered with the Brazilian Securities and Exchange Commission, from 2010 to 2025, with eight annual indicators'),
    ('The index does not outperform the best individual indicators, and the gap comes entirely from firms of the first type',
     'The index does not outperform the best individual indicators, and the advantage of interest coverage comes entirely from firms of the first type'),
]
for antigo, novo in RESUMO + ABSTRACT:
    add(op='substituir', antigo=antigo, novo=novo, motivo='resumo: a decomposição compara a cobertura de juros com o índice')

# ------------------------------------------------------------------ introdução
add(op='substituir',
    antigo='diferença de 0,327 ponto em boa parte mecânica, e 0,377 contra 0,522 em dois anos, horizonte em que a ordenação do escore se inverte.',
    novo='diferença de 0,327 ponto em boa parte mecânica, e 0,377 contra 0,522 na entrada no segundo ano, entre as firmas que passam pelo '
         'primeiro sem se tornar vulneráveis, recorte em que a ordenação do escore se inverte.')
add(op='substituir',
    antigo='Mantidos fixos os modelos, essas 66 entradas respondem por 0,145 ponto da diferença agregada de 0,131 ponto entre a cobertura de '
           'juros e o escore, e os demais grupos de entradas, somados, por −0,014 ponto.',
    novo='Na decomposição da diferença agregada de 0,131 ponto entre a cobertura de juros e o escore, com os modelos fixos, essas 66 '
         'entradas respondem por 0,145 ponto, e os demais grupos de entradas, somados, por −0,014 ponto.')
add(op='substituir',
    antigo='o escore classifica essas firmas como robustas: no horizonte de dois anos, sua área sob a curva',
    novo='o escore classifica essas firmas como robustas: na entrada no segundo ano, sua área sob a curva')

# ------------------------------------------------------------------ método: convenção de nomes dos horizontes
add(op='paragrafo', inicio='A amostra de estimação é, coerentemente, restrita às firmas em risco',
    novo='A amostra de estimação é, coerentemente, restrita às firmas em risco: para o horizonte de um ano, aquelas fora do estado de '
         'vulnerabilidade em t; para o segundo horizonte, aquelas fora do estado em t e em t + 1. Como a segunda condição ainda não é '
         'conhecida no momento da previsão, esse segundo horizonte estima a entrada no segundo ano entre as firmas que passaram pelo '
         'primeiro sem se tornar vulneráveis, e é assim designado no texto e nas tabelas: entrada no segundo ano. A subseção 6.3 '
         'complementa essa leitura com a entrada em até dois anos entre todas as firmas fora do estado em t, expressão reservada a essa '
         'segunda análise. A especificação por estado é reportada integralmente como análise de sensibilidade na subseção 6.4.')
add(op='substituir',
    antigo='no modelo com horizonte de dois anos, horizonte cuja interpretação preditiva não é afetada',
    novo='no modelo de entrada no segundo ano, cuja interpretação preditiva não é afetada')
add(op='substituir',
    antigo='com os mesmos modelos e as mesmas predições fora da amostra, nos dois horizontes, e nenhum subconjunto',
    novo='com os mesmos modelos e as mesmas predições fora da amostra, no horizonte de um ano e na entrada no segundo ano, e nenhum subconjunto')
add(op='substituir',
    antigo='O horizonte de dois anos também não está exposto, porque qualquer evento de t + 2 ocorre após a divulgação das demonstrações de t.',
    novo='A entrada no segundo ano também não está exposta, porque qualquer evento de t + 2 ocorre após a divulgação das demonstrações '
         'de t. Na entrada em até dois anos, a exposição é a mesma do horizonte de um ano e se limita às entradas por recuperação '
         'judicial em t + 1.')

# ------------------------------------------------------------------ 6.3 e 6.4
add(op='substituir', antigo='A Tabela 9 reporta a comparação fora da amostra nos dois horizontes,',
    novo='A Tabela 9 reporta a comparação fora da amostra no horizonte de um ano e na entrada no segundo ano,')
add(op='celula', tabela='Horizonte de dois anosComponentes principais', linha='Horizonte de dois anos', coluna=0,
    antigo='Horizonte de dois anos', novo=SEG)
add(op='substituir',
    antigo='Amostra comum de 5.037 observações e 149 entradas no horizonte de um ano, e 4.288 e 126 no de dois.',
    novo='Amostra comum de 5.037 observações e 149 entradas no horizonte de um ano e, na entrada no segundo ano, restrita às firmas '
         'fora do estado em t e em t + 1, de 4.288 observações e 126 entradas.')
add(op='substituir', antigo='No horizonte de dois anos, a amostra da Tabela 9 é condicionada',
    novo='Na segunda parte da Tabela 9, a amostra é condicionada')
add(op='substituir', antigo='a rejeição de H2 vale, portanto, também no horizonte de dois anos.',
    novo='a rejeição de H2 vale, portanto, também na entrada em até dois anos.')
add(op='substituir', antigo='No horizonte de dois anos, com 34 entradas, nenhuma diferença alcança significância',
    novo='Na entrada no segundo ano, com 34 entradas, nenhuma diferença alcança significância')
add(op='substituir', antigo='nos dois horizontes, com a codificação por estado em paralelo como sensibilidade.',
    novo='em um ano e no segundo ano, com a codificação por estado em paralelo como sensibilidade.')
add(op='celula', tabela='Transição, um ano', linha='', coluna=2, antigo='Transição, dois anos', novo='Transição, segundo ano')
add(op='substituir', antigo='Fonte: elaboração própria. Erros-padrão agrupados por firma. Todos os modelos incluem',
    novo='Fonte: elaboração própria. Transição: entrada em vulnerabilidade em t + 1, entre as firmas fora do estado em t, e entrada no '
         'segundo ano, entre as firmas fora do estado em t e em t + 1. Estado: estar em vulnerabilidade em t + 1 ou em t + 2, sobre '
         'todas as observações. Erros-padrão agrupados por firma. Todos os modelos incluem')
add(op='substituir',
    antigo='tanto em um ano quanto em dois, com coeficientes de 0,342 e 0,214. A evidência sustenta H3, e o horizonte de dois anos é o que '
           'a sustenta de forma mais estrita: pelas razões expostas na subseção 4.6, ele não está exposto',
    novo='tanto em um ano quanto no segundo ano, com coeficientes de 0,342 e 0,214. A evidência sustenta H3, e a entrada no segundo ano '
         'é o que a sustenta de forma mais estrita: pelas razões expostas na subseção 4.6, ela não está exposta')

# ------------------------------------------------------------------ 6.5: a Tabela 12 vai para o apêndice (A.7)
add(op='paragrafo', inicio='A Tabela 12 reporta a área sob a curva',
    novo='A Tabela 13 e a Figura 4 comparam os preditores quando o conjunto de eventos é restrito a um tipo de entrada, mantidos os '
         'mesmos não eventos e as mesmas predições fora da amostra. A comparação é feita sobre os subconjuntos puros, em que cada entrada '
         'satisfaz um único critério: 66 entradas apenas por prejuízo operacional, 51 apenas por patrimônio líquido negativo e 11 apenas '
         'por recuperação judicial. A Tabela A.7, no apêndice, repete a comparação com os tipos não exclusivos, em que uma entrada pode '
         'satisfazer mais de um critério, com médias sobre dez atribuições de firmas a partições. Nada é selecionado: as linhas de tipo, '
         'somadas às sobreposições, recompõem o total.', motivo='Tabela 12 ao apêndice, como combinado com o orientador')
add(op='remover', inicio='Os tipos da Tabela 12 não são mutuamente exclusivos')
add(op='substituir', antigo='O padrão é nítido e se repete nos dois horizontes, mas exige precisão na leitura.',
    novo='O padrão é nítido e se repete no horizonte de um ano e na entrada no segundo ano, mas exige precisão na leitura.')
add(op='substituir', antigo='na atribuição de referência, detalhada na Tabela 13, alcança 0,647 em um ano',
    novo='na atribuição de referência, alcança 0,647 em um ano')
add(op='celula', tabela='Horizonte de dois anosSomente por EBITDA', linha='Horizonte de dois anos', coluna=0,
    antigo='Horizonte de dois anos', novo=SEG)
add(op='substituir', antigo='Tabela 12 – Desempenho fora da amostra por tipo de entrada',
    novo='Tabela A.7 – Desempenho fora da amostra por tipo de entrada')
add(op='mover_apos', inicio='Tabela A.7 – Desempenho fora da amostra por tipo de entrada',
    ancora='Fonte: elaboração própria. Amostra de 5.037 observações e 149 entradas. Todas as especificações', n=3)
add(op='manter_junto', legenda='Tabela A.7 – Desempenho fora da amostra por tipo de entrada')
for rot in ('Prejuízo operacional', 'Patrimônio negativo', 'Recuperação judicial'):
    add(op='celula', tabela='PLS menos F', linha=f'{rot}, dois anos', coluna=0, antigo=f'{rot}, dois anos', novo=f'{rot}, segundo ano')
add(op='substituir', antigo='No horizonte de dois anos, as 52 entradas somente pelo critério de EBITDA respondem por 0,060 ponto',
    novo='Na entrada no segundo ano, as 52 entradas somente pelo critério de EBITDA respondem por 0,060 ponto')
add(op='celula', tabela='Horizonte de dois anosSomente EBITDA', linha='Horizonte de dois anos', coluna=0,
    antigo='Horizonte de dois anos', novo=SEG)
add(op='substituir', antigo='Ela não basta, porém, porque no horizonte de dois anos, em que essa condição',
    novo='Ela não basta, porém, porque na entrada no segundo ano, em que essa condição')
add(op='substituir', antigo='Medianas no exercício da previsão, horizonte de dois anos, sobre a amostra de risco.',
    novo='Medianas no exercício da previsão, na amostra de risco da entrada no segundo ano.')

# ------------------------------------------------------------------ 6.6 e 6.7
add(op='substituir', antigo='No horizonte de dois anos, alcança 0,722 e supera a cobertura de juros',
    novo='Na entrada no segundo ano, alcança 0,722 e supera a cobertura de juros')
add(op='substituir',
    antigo='acompanha o melhor indicador isolado nos dois horizontes, a cobertura de juros em um ano e o retorno sobre ativos em dois, sem superá-lo.',
    novo='acompanha o melhor indicador isolado em cada caso, a cobertura de juros em um ano e o retorno sobre ativos no segundo ano, sem superá-lo.')
add(op='substituir', antigo='e 0,888 nas 11 por recuperação judicial; em dois anos, 0,576, 0,802 e 0,798',
    novo='e 0,888 nas 11 por recuperação judicial; na entrada no segundo ano, 0,576, 0,802 e 0,798')
add(op='substituir',
    antigo='referem-se ao limiar que atinge sensibilidade de 80% nas firmas de treino, aplicado às de teste.',
    novo='referem-se ao limiar que atinge sensibilidade de 80% nas firmas de treino, aplicado às de teste; nesse mesmo limiar, o valor '
         'preditivo negativo, que a tabela não reporta, fica entre 0,989 e 0,993 em todos os modelos.',
    motivo='o VPN é o do limiar de 80% de sensibilidade (row[80] em 14_metricas_calibradas.py)')
add(op='substituir',
    antigo='com pt = 1/11 (razão de custo de dez para um), sinalizando os firma-anos com probabilidade prevista de pelo menos 1/11, sobre '
           'as predições fora da amostra de todas as partições reunidas; a de não sinalizar ninguém é zero.',
    novo='com pt = 1/11. A razão de custo de dez para um supõe que deixar de sinalizar uma firma que entra em vulnerabilidade custa dez '
         'vezes mais do que sinalizar uma que não entra; sob essa razão, 1/11 é a probabilidade prevista a partir da qual sinalizar '
         'compensa. São sinalizados os firma-anos com probabilidade prevista de pelo menos 1/11, sobre as predições fora da amostra de '
         'todas as partições reunidas; a decisão líquida de não sinalizar ninguém é zero.')
add(op='substituir', antigo=' No mesmo limiar, o valor preditivo negativo fica entre 0,989 e 0,993 em todos os modelos.', novo='')
add(op='substituir', antigo='A decisão líquida usa outro limiar: com razão de custo de dez para um, ela é calculada',
    novo='A decisão líquida usa outro limiar. Com razão de custo de dez para um, isto é, supondo que deixar de sinalizar uma firma que '
         'entra em vulnerabilidade custe dez vezes mais do que sinalizar uma que não entra, ela é calculada')
add(op='substituir', antigo='No horizonte de dois anos, as métricas de probabilidade aproximam-se',
    novo='Na entrada no segundo ano, as métricas de probabilidade aproximam-se')
add(op='substituir', antigo='5.037 firma-anos e 149 entradas em um ano, 4.288 e 126 em dois.',
    novo='5.037 firma-anos e 149 entradas em um ano, 4.288 e 126 na entrada no segundo ano.')
add(op='substituir', antigo='No horizonte de dois anos, as probabilidades médias previstas',
    novo='Na entrada no segundo ano, as probabilidades médias previstas')

# ------------------------------------------------------------------ 6.9, conclusão e apêndice
add(op='substituir', antigo='e no horizonte de dois anos a diferença entre a cobertura de juros e o escore sintético passa a resistir',
    novo='e na entrada no segundo ano a diferença entre a cobertura de juros e o escore sintético passa a resistir')
add(op='substituir', antigo='antecipa a entrada em vulnerabilidade com significância nos dois horizontes.',
    novo='antecipa a entrada em vulnerabilidade com significância em um ano e no segundo ano.')
add(op='substituir',
    antigo='A contribuição está em mostrar que essa conclusão agregada é produzida por um dos três tipos de entrada.',
    novo='A contribuição está em mostrar que a desvantagem agregada do escore diante da cobertura de juros é produzida por um dos três '
         'tipos de entrada.', motivo='conclusão: a decomposição compara a cobertura de juros com o escore')
add(op='substituir',
    antigo='contraste em boa parte mecânico, e 0,377 contra 0,522 em dois anos, horizonte em que a ordenação do escore se inverte. Mantidos '
           'fixos os modelos, essas 66 entradas respondem por 0,145 ponto da diferença agregada de 0,131 ponto entre a cobertura de juros '
           'e o escore, e os demais grupos, somados, por −0,014 ponto.',
    novo='contraste em boa parte mecânico, e 0,377 contra 0,522 na entrada no segundo ano, entre as firmas que passam pelo primeiro sem '
         'se tornar vulneráveis, recorte em que a ordenação do escore se inverte. Na decomposição da diferença agregada de 0,131 ponto '
         'entre a cobertura de juros e o escore, com os modelos fixos, essas 66 entradas respondem por 0,145 ponto, e os demais grupos, '
         'somados, por −0,014 ponto.')
add(op='substituir', antigo='a ponto de a ordenação se inverter no horizonte de dois anos.',
    novo='a ponto de a ordenação se inverter na entrada no segundo ano.')
add(op='substituir', antigo='acompanha o melhor indicador isolado nos dois horizontes, sem superá-lo, o que reforça essa leitura.',
    novo='acompanha o melhor indicador isolado em um ano e no segundo ano, sem superá-lo, o que reforça essa leitura.')
add(op='celula', tabela='AUC, dois anos', linha='Escore ou métrica', coluna=4, antigo='AUC, dois anos', novo='AUC, segundo ano')
add(op='substituir', antigo='40 entradas em 1.788 observações no horizonte de um ano e 34 em 1.611 no de dois.',
    novo='40 entradas em 1.788 observações no horizonte de um ano e 34 em 1.611 na entrada no segundo ano.')
add(op='substituir', antigo='no horizonte de dois anos nenhuma diferença é significativa.',
    novo='na entrada no segundo ano nenhuma diferença é significativa.')

# ------------------------------------------------------------------ figuras com o rótulo novo no segundo painel
add(op='trocar_imagem', legenda='Figura 4 – Desempenho fora da amostra por rota de deterioração', imagem='fig3_decomposicao.png')
add(op='trocar_imagem', legenda='Figura 5 – Calibração por decis', imagem='fig_calibracao.png')

saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alteracoes_v8.json')
json.dump(A_, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(A_), 'alteracoes ->', saida)
