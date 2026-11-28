"""Monta alteracoes_v7.json: segunda rodada de comentários do orientador (e-mail de 28/11/2026), aplicada sobre a v6.

Todos os números vêm dos resultados do código: revisao_orientador.pkl (script 19), blocoA.pkl, blocoG3.pkl, puros.pkl
e blocoD.csv. Uso: python alteracoes_v7.py <pasta do executar.sh>"""
import sys, os, json, pickle
import numpy as np, pandas as pd

R = sys.argv[1]
L = lambda f: pickle.load(open(os.path.join(R, f), 'rb'))
RO, A, G3, PU = L('revisao_orientador.pkl'), L('blocoA.pkl'), L('blocoG3.pkl'), L('puros.pkl')
D = pd.read_csv(os.path.join(R, 'blocoD.csv'))
DADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dados')

f3 = lambda x: f'{x:.3f}'.replace('.', ',')
f4 = lambda x: f'{x:.4f}'.replace('.', ',')
s3 = lambda x: ('−' if round(x, 3) < 0 else '+') + f'{abs(x):.3f}'.replace('.', ',')
ic = lambda lo, hi: f'[{s3(lo)}; {s3(hi)}]'
pc = lambda x: f'{100 * x:.1f}'.replace('.', ',') + '%'
mil = lambda n: f'{n:,}'.replace(',', '.')
def pb(p, ajustado=False):
    if p <= 1 / 1000: return '<0,004' if ajustado else '<0,001'
    return f3(p)
def auc(x, y):
    r = pd.Series(x).rank().values; n1 = int(y.sum()); return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))

A_ = []
add = lambda **k: A_.append(k)

# ------------------------------------------------------------------ números de apoio
dc1, dc2 = RO['decomp'][1]['COB'], RO['decomp'][2]['COB']
g1, g2 = dc1['grupos'], dc2['grupos']
assert g1[0]['nome'] == 'Somente EBITDA' and g1[0]['contrib'] > dc1['total']
outros_pos = [g for g in g1[1:] if g['lo'] > 0]
assert not outros_pos, 'algum outro grupo tem contribuicao positiva distinguivel: rever o texto'
pu_rj = PU[(1, 'RJ puras')]['COB']; pu_pl = PU[(1, 'PL puras')]
n_pl, n_rj = PU[(1, 'PL puras')]['n'], PU[(1, 'RJ puras')]['n']
ps, ps2 = RO['persist']['entrada pelo critério de EBITDA'], RO['persist']['somente pelo critério de EBITDA']
cu, cu_s = RO['cumul']['principal'], RO['cumul']['censuradas como não evento']
cal = RO['cal']; n_and = int((cal['tabela'].natureza_1o_doc == 'andamento').sum()); c20, c4 = cal['sem as entradas com RJ'], cal['sem as entradas com RJ anterior à DFP']
nb = RO['nb_op']
E1, y1, p1 = A[1]['ref']; E2_, y2, p2 = A[2]['ref']
d9 = lambda h, m: D[(D.h == h) & (D.comparacao == f'{m} vs F')].iloc[0]
assert d9(1, 'LC').hi < 0 and d9(1, 'ALV').hi < 0 and d9(1, 'BA').p_bonf > .05
assert d9(2, 'COB').p_bonf > .05 and d9(2, 'GB').p_bonf < .05 and d9(2, 'ROA').p_bonf < .05
for m in ['GB', 'COB', 'ROA', 'LC', 'ALV']: assert cu[m][5] < .05, m           # todas resistem a Bonferroni no cumulativo
assert cu['BA'][2] < 0 < cu['BA'][3] and cu_s['COB'][3] > 0 and cu_s['COB'][2] > 0
ULT = int(pd.read_csv(os.path.join(DADOS, 'painel_completo.csv')).ano.max())
sig = lambda d: d[1] > 0 or d[2] < 0                                    # intervalo exclui o zero

# ------------------------------------------------------------------ título, resumo e abstract
add(op='substituir', antigo='Duas rotas para a vulnerabilidade:', novo='Três rotas para a vulnerabilidade:')
RESUMO = ('Entre 2010 e 2025, em média quatro em cada dez companhias abertas não financeiras brasileiras não geraram resultado '
          'operacional suficiente para cobrir suas despesas financeiras, e 72 companhias recorreram à recuperação judicial ou '
          'extrajudicial. Identificar essas empresas com antecedência interessa a credores, investidores e reguladores. Investiga-se '
          'se reunir vários indicadores contábeis em um único índice de fragilidade financeira antecipa essas dificuldades melhor do '
          'que os indicadores mais informativos usados isoladamente. O índice é construído por componentes principais, técnica que '
          'resume os indicadores sem considerar quais empresas entraram em dificuldade, e é comparado a indicadores isolados e a '
          'modelos que aprendem com essas ocorrências, sempre em empresas não usadas na estimação. Uma análise exploratória, feita '
          'depois desse teste, separa as dificuldades em três tipos (EBITDA negativo por dois exercícios consecutivos, patrimônio '
          'líquido negativo e recuperação judicial) e mede quanto cada um responde pela diferença de desempenho. Os dados reúnem as demonstrações anuais de 727 companhias registradas na Comissão de Valores '
          'Mobiliários, de 2010 a 2025, e oito indicadores de liquidez, estrutura de capital, rentabilidade e capacidade de pagar a '
          'dívida. O índice não supera os melhores indicadores isolados, e a diferença vem inteiramente das empresas do primeiro '
          'tipo: com pouca dívida e boa liquidez, elas tendem a parecer sólidas a um índice dominado pela estrutura do balanço. Nos '
          'outros dois tipos, com poucas empresas, as comparações não apontam diferença, mas tampouco demonstram desempenho igual. '
          'A utilidade de agregar indicadores '
          'depende, portanto, do tipo de deterioração que se quer antecipar.')
ABSTRACT = ('Between 2010 and 2025, on average four in ten Brazilian non-financial listed companies did not generate enough operating '
            'income to cover their financial expenses, and 72 companies filed for judicial or out-of-court reorganization. Identifying '
            'these firms in advance matters to creditors, investors and regulators. This paper investigates whether combining several '
            'accounting indicators into a single financial fragility index anticipates these difficulties better than the most '
            'informative indicators used individually. The index is built by principal components, a technique that summarizes the '
            'indicators without considering which firms ran into difficulty, and it is compared with individual indicators and with '
            'models that learn from those occurrences, always on firms not used in estimation. An exploratory analysis, carried out '
            'after this test, separates the difficulties into three types (negative EBITDA in two consecutive years, negative equity '
            'and judicial reorganization) and measures how much each one accounts for the performance gap. The data comprise the annual statements of 727 companies registered with the Brazilian Securities and '
            'Exchange Commission, from 2010 to 2025, and eight indicators of liquidity, capital structure, profitability and '
            'debt-service capacity. The index does not outperform the best individual indicators, and the gap comes entirely from '
            'firms of the first type: with little debt and good liquidity, they tend to look sound to an index dominated by '
            'balance-sheet structure. For the other two types, with few firms, the comparisons show no difference, but neither do '
            'they establish equal performance. The value of '
            'aggregating indicators therefore depends on the kind of deterioration one seeks to anticipate.')
add(op='paragrafo', inicio='Entre 2010 e 2025, em média quatro em cada dez', novo=RESUMO)
add(op='paragrafo', inicio='Between 2010 and 2025, on average four in ten', novo=ABSTRACT)

# ------------------------------------------------------------------ introdução
add(op='substituir',
    antigo='Nas entradas por patrimônio líquido negativo e nas entradas por recuperação judicial, nenhuma diferença contra as razões '
           'isoladas é estatisticamente distinguível. O escore não é',
    novo=f'Mantidos fixos os modelos, essas {g1[0]["n"]} entradas respondem por {f3(g1[0]["contrib"])} ponto da diferença agregada de '
         f'{f3(dc1["total"])} ponto entre a cobertura de juros e o escore, e os demais grupos de entradas, somados, por '
         f'{s3(dc1["sem_ebitda_puro"])} ponto. Nas entradas por patrimônio líquido negativo e por recuperação judicial, nenhuma '
         f'diferença contra as razões isoladas é estatisticamente distinguível, mas, com {n_pl} e {n_rj} entradas exclusivas, os '
         f'intervalos ainda admitem diferenças relevantes nas duas direções, sobretudo no caso da recuperação judicial. O escore não é')
add(op='substituir', antigo='As firmas que entram por patrimônio líquido negativo apresentam o perfil oposto, e ali o escore acompanha as melhores alternativas.',
    novo='As firmas que entram por patrimônio líquido negativo apresentam o perfil oposto, e ali nenhuma desvantagem do escore é distinguível.')
add(op='substituir', antigo='Avaliar as duas rotas sobre a mesma amostra', novo='Avaliar as duas propostas sobre a mesma amostra')

# ------------------------------------------------------------------ 4.3, 4.4 e 4.6
add(op='substituir', antigo='para o horizonte de dois anos, aquelas fora do estado em t e em t + 1.',
    novo='para o horizonte de dois anos, aquelas fora do estado em t e em t + 1. Como a segunda condição ainda não é conhecida no '
         'momento da previsão, o horizonte de dois anos estima a entrada no segundo ano entre as firmas que passaram pelo primeiro '
         'sem se tornar vulneráveis. A subseção 6.3 complementa essa leitura com a entrada em até dois anos entre todas as firmas '
         'fora do estado em t.')
add(op='substituir', antigo='seja preservada em cada réplica.',
    novo='seja preservada em cada réplica. As predições fora da amostra são mantidas fixas: cada réplica reamostra firmas e recalcula '
         'as áreas sob a curva, sem reestimar os modelos.')
add(op='substituir',
    antigo='Como o painel registra apenas o ano da divulgação, não é possível distinguir, entre essas, as divulgadas antes e depois das '
           'demonstrações de t, e o tratamento conservador consiste em reestimar os modelos excluindo-as integralmente. A subseção 6.8 '
           'mostra que essa exclusão praticamente não altera o desempenho de nenhum modelo.',
    novo=f'Para cada uma das {cal["n"]}, a data do primeiro documento da recuperação foi comparada com a data em que a primeira versão '
         f'das demonstrações de t foi entregue à CVM. Em {cal["anteriores"]} delas, {cal["anteriores_so_rj"]} exclusivas por '
         f'recuperação, o documento antecede a divulgação das demonstrações. A subseção 6.8 reestima os modelos sem as {cal["n"]} '
         f'entradas e sem as {cal["anteriores"]}, e nenhuma conclusão muda.')

# ------------------------------------------------------------------ 6.3: Brito e Assaf Neto e horizonte cumulativo
add(op='substituir',
    antigo='O único benchmark que o escore não perde é o modelo de Brito e Assaf Neto, que ele supera por 0,028 ponto sem significância estatística.',
    novo=f'O escore supera a liquidez corrente e a alavancagem, por {f3(-d9(1, "LC").dif)} e {f3(-d9(1, "ALV").dif)} ponto, com '
         f'diferenças que resistem à correção, e fica à frente do modelo de Brito e Assaf Neto por {f3(-d9(1, "BA").dif)} ponto, sem '
         f'significância estatística.')
c9 = {m: d9(2, m) for m in ['GB', 'ROA', 'PLS', 'COB']}
cp = RO['cumul']['puros']
assert cp['EBITDA']['COB'][2] > 0 and cp['PL']['COB'][2] < 0 < cp['PL']['COB'][3] and cp['RJ']['COB'][2] < 0 < cp['RJ']['COB'][3]
assert RO['cumul']['entradas_t1'] + RO['cumul']['entradas_t2'] == cu['eventos']
par_cumul = (
    f'No horizonte de dois anos, a amostra da Tabela 9 é condicionada às firmas que passam por t + 1 sem entrar em vulnerabilidade, '
    f'condição ainda desconhecida no momento da previsão; o que ela estima é a entrada no segundo ano entre as firmas que '
    f'atravessaram o primeiro. Nesse recorte, o escore sintético alcança {f3(auc(p2["F"], y2))} e fica atrás das árvores impulsionadas '
    f'e do retorno sobre ativos, com diferenças que resistem à correção de Bonferroni, e do escore supervisionado; contra a cobertura '
    f'de juros, a diferença de {f3(c9["COB"].dif)} ponto perde a significância depois da correção. A Tabela {{TAB:cumul}} '
    f'complementa essa leitura com a entrada em até dois anos entre todas as firmas fora do estado de vulnerabilidade em t: o evento '
    f'é a entrada em t + 1 ou, para as que não entram em t + 1, em t + 2. Para que todo desfecho seja observável, os exercícios vão '
    f'até {ULT - 2}, e as {RO["cumul"]["censuradas"]} observações de firmas que não entram em t + 1 e deixam o painel antes de t + 2 '
    f'têm desfecho desconhecido e são excluídas; tratá-las como não evento não altera nenhuma comparação. Com {mil(cu["n"])} '
    f'observações e {cu["eventos"]} entradas, o escore sintético alcança {f3(cu["F"])}, contra {f3(cu["COB"][0])} da cobertura de '
    f'juros, {f3(cu["ROA"][0])} do retorno sobre ativos e {f3(cu["GB"][0])} da referência não linear, e todas essas diferenças '
    f'resistem à correção de Bonferroni; o modelo de Brito e Assaf Neto, com {f3(cu["BA"][0])}, não se distingue do escore. Das '
    f'{cu["eventos"]} entradas, {RO["cumul"]["entradas_t1"]} ocorrem já em t + 1, e a análise herda parte da sobreposição mecânica '
    f'do horizonte de um ano. Por tipo de entrada, o padrão se repete: nas {cp["EBITDA"]["n"]} entradas somente pelo critério de '
    f'EBITDA, a cobertura de juros supera o escore por {f3(cp["EBITDA"]["COB"][1])} ponto, com intervalo de '
    f'{s3(cp["EBITDA"]["COB"][2])} a {s3(cp["EBITDA"]["COB"][3])}; nas {cp["PL"]["n"]} somente por patrimônio líquido negativo e '
    f'nas {cp["RJ"]["n"]} somente por recuperação judicial, as diferenças, de {s3(cp["PL"]["COB"][1])} e {s3(cp["RJ"]["COB"][1])}, '
    f'têm intervalos que contêm o zero. Sem o condicionamento ao primeiro ano, a rejeição de H2 vale, portanto, também no '
    f'horizonte de dois anos.')
add(op='inserir_apos', ancora='No horizonte de um ano, o escore sintético alcança 0,763', modelo='No horizonte de um ano, o escore sintético alcança 0,763',
    textos=[par_cumul])
ordem = sorted(['GB', 'COB', 'PLS', 'ROA', 'BA', 'LC', 'ALV'], key=lambda m: -cu[m][0])
nome = {'GB': 'Árvores impulsionadas', 'COB': 'Cobertura de juros', 'PLS': 'Mínimos quadrados parciais', 'ROA': 'Retorno sobre ativos',
        'BA': 'Brito e Assaf Neto', 'LC': 'Liquidez corrente', 'ALV': 'Alavancagem'}
lin = [['Escore ou métrica, até dois anos', 'AUC', 'Diferença', 'IC 95%', 'p bootstrap', 'p ajustado', 'p DeLong'],
       ['Componentes principais (F)', f3(cu['F']), '—', '—', '—', '—', '—']]
for m in ordem:
    v = cu[m]
    p_aj = pb(v[4]) if m == 'PLS' else ('<0,004' if v[4] <= 1 / 1000 else f3(v[5]))
    lin.append([nome[m], f3(v[0]), s3(v[1]), ic(v[2], v[3]), pb(v[4]), p_aj, pb(v[6])])
add(op='tabela_apos', ancora='No horizonte de dois anos, a amostra da Tabela 9', modelo_legenda='Tabela 9 – ',
    legenda='Tabela {TAB:cumul} – Entrada em vulnerabilidade em até dois anos, todas as firmas fora do estado em t',
    linhas=lin,
    fonte=f'Fonte: elaboração própria. Evento: entrada em t + 1 ou, para as firmas que não entram em t + 1, em t + 2, entre as firmas '
          f'fora do estado de vulnerabilidade em t, exercícios de 2010 a {ULT - 2}: {mil(cu["n"])} observações, {cu["eventos"]} '
          f'entradas e {cu["firmas"]} firmas. Excluídas {RO["cumul"]["censuradas"]} observações de firmas que não entram em t + 1 e '
          f'deixam o painel antes de t + 2. Modelos reestimados para esse evento, com a mesma atribuição de firmas a partições e o '
          f'mesmo procedimento da Tabela 9. Intervalos e p-valores por bootstrap agrupado por firma, com 2.000 reamostragens; p '
          f'ajustado por Bonferroni para as seis comparações contra benchmarks e referência não linear; a comparação com mínimos '
          f'quadrados parciais não é ajustada. Teste de DeLong como referência convencional.')

# ------------------------------------------------------------------ 6.5: empate, amplitude, decomposição e persistência
add(op='substituir', antigo='mas os intervalos contêm o zero: o que se observa é empate, e não superioridade.',
    novo='mas os intervalos contêm o zero e admitem diferenças relevantes nas duas direções: não há superioridade, e tampouco está '
         'demonstrada a equivalência.')
add(op='substituir',
    antigo='o intervalo de confiança da diferença contra a cobertura de juros tem amplitude de 0,116 ponto',
    novo=f'o intervalo de confiança da diferença contra a cobertura de juros vai de {s3(pu_rj[2])} a {s3(pu_rj[3])}, com amplitude de '
         f'{f3(pu_rj[3] - pu_rj[2])} ponto')
assert abs(PU[(1, 'RJ amplitude')] - (pu_rj[3] - pu_rj[2])) < 1e-9, 'rodar de novo o script 13 corrigido'
par_dec = (
    f'A reestimação muda os modelos junto com a amostra. A Tabela {{TAB:decomp}} mede a mesma questão sem reestimar nada: decompõe a '
    f'diferença agregada de área sob a curva entre a cobertura de juros e o escore sintético na contribuição de cada grupo '
    f'mutuamente exclusivo de entradas, inclusive os que satisfazem mais de um critério, mantidos fixos os modelos, as predições '
    f'fora da amostra e o grupo de não eventos. Como a área sob a curva é a média, sobre as entradas, da fração de não eventos com '
    f'escore inferior, a diferença agregada é a soma das diferenças de cada grupo ponderadas pela participação do grupo nas entradas. '
    f'No horizonte de um ano, as {g1[0]["n"]} entradas somente pelo critério de EBITDA respondem por {f3(g1[0]["contrib"])} ponto, com '
    f'intervalo de {s3(g1[0]["lo"])} a {s3(g1[0]["hi"])}, mais do que a diferença agregada de {f3(dc1["total"])} ponto; os outros seis '
    f'grupos, somados, contribuem com {s3(dc1["sem_ebitda_puro"])} ponto, com intervalo de {s3(dc1["sem_ebitda_puro_ic"][0])} a '
    f'{s3(dc1["sem_ebitda_puro_ic"][1])}, e nenhum deles tem contribuição positiva distinguível de zero. No horizonte de dois anos, '
    f'as {g2[0]["n"]} entradas somente pelo critério de EBITDA respondem por {f3(g2[0]["contrib"])} ponto, com intervalo de '
    f'{s3(g2[0]["lo"])} a {s3(g2[0]["hi"])}, de uma diferença agregada de {f3(dc2["total"])} ponto, e os demais grupos somam '
    f'{s3(dc2["sem_ebitda_puro"])}. A decomposição complementa a Tabela A.4, em que a mudança na definição do evento leva à '
    f'reestimação dos modelos: aqui nada é reestimado, e o resultado mostra de que tipo de entrada vem a vantagem observada da '
    f'cobertura de juros.')
add(op='inserir_apos', ancora='A reestimação sem as entradas por prejuízo operacional completa o quadro.',
    modelo='A reestimação sem as entradas por prejuízo operacional completa o quadro.', textos=[par_dec])
lin = [['Grupo de entradas', 'Entradas', 'Participação', 'AUC de F', 'AUC da cobertura', 'Contribuição', 'IC 95%']]
for h, dc, rot in [(1, dc1, 'Horizonte de um ano'), (2, dc2, 'Horizonte de dois anos')]:
    E_, y_, p_ = A[h]['ref']; n1 = RO['decomp'][h]['n1']
    lin.append([rot, '', '', '', '', '', ''])
    for g in dc['grupos']:
        lin.append([g['nome'], str(g['n']), pc(g['n'] / n1), f3(g['auc_F']), f3(g['auc_alt']), s3(g['contrib']), ic(g['lo'], g['hi'])])
    lin.append(['Todas as entradas', str(n1), pc(1.), f3(auc(p_['F'], y_)), f3(auc(p_['COB'], y_)), s3(dc['total']), ic(dc['total_lo'], dc['total_hi'])])
add(op='tabela_apos', ancora='A reestimação muda os modelos junto com a amostra.', modelo_legenda='Tabela 12 – ',
    legenda='Tabela {TAB:decomp} – Decomposição da diferença de área sob a curva entre a cobertura de juros e o escore sintético, '
            'por grupo de entradas',
    linhas=lin, larguras=[2451, 980, 1100, 860, 1000, 1030, 1650],
    fonte='Fonte: elaboração própria. Grupos mutuamente exclusivos, pelos critérios que cada entrada satisfaz. A contribuição de cada '
          'grupo é a sua participação nas entradas multiplicada pela diferença entre a área sob a curva da cobertura de juros e a do '
          'escore sintético no grupo, calculadas contra todos os não eventos; as contribuições somam a diferença agregada da Tabela 9. '
          'Predições fora da amostra fixas, na atribuição de referência. Intervalos por bootstrap agrupado por firma, com 2.000 '
          'reamostragens de firmas, sem reestimação dos modelos e sem correção por multiplicidade.')

# persistência do EBITDA negativo: a frase da composição sai do fim do parágrafo e volta depois da nova tabela
FRASE_COMP = ('A segunda explicação é de composição, e os dados são consistentes com ela: a Tabela 13 reporta o perfil das firmas no '
              'momento da previsão, separadas pela rota de deterioração que seguem.')
add(op='substituir', antigo=' ' + FRASE_COMP, novo='')
sup = [m for m in ['COB', 'ROA', 'PLS', 'GB'] if sig(ps['dif_' + m][:3]) and ps['dif_' + m][0] > 0]
nomes_sup = {'PLS': 'o escore supervisionado', 'GB': 'a referência não linear', 'COB': 'a cobertura de juros', 'ROA': 'o retorno sobre ativos'}
assert 'COB' not in sup and 'ROA' not in sup, 'rever o texto: cobertura ou ROA passou a superar o escore com intervalo fora do zero'
txt_sup = ' e '.join(nomes_sup[m] for m in sup)
par_pers = (
    f'A queda para 0,592 responde a uma pergunta concreta: dado um primeiro exercício de EBITDA negativo, quais firmas terão um '
    f'segundo? A Tabela {{TAB:persist}} restringe a amostra às {ps["n"]} observações, de {ps["firmas"]} firmas, com EBITDA negativo '
    f'em t e toma como evento a entrada pelo critério de EBITDA em t + 1, isto é, um segundo exercício consecutivo de EBITDA '
    f'negativo: são {ps["eventos"]} entradas, de {ps["firmas_ev"]} firmas. Nesse grupo, nenhum indicador discrimina bem. A cobertura '
    f'de juros alcança {f3(ps["auc_COB"])} e o retorno sobre ativos {f3(ps["auc_ROA"])}; o escore sintético, com {f3(ps["auc_F"])}, '
    f'fica perto do acaso. A diferença entre a cobertura e o escore, de {f3(ps["dif_COB"][0])} ponto, tem intervalo de '
    f'{s3(ps["dif_COB"][1])} a {s3(ps["dif_COB"][2])}, e a do retorno sobre ativos não é distinguível; só {txt_sup} '
    f'{"superam" if len(sup) > 1 else "supera"} o escore com intervalo que exclui o zero. Restrito às {ps2["eventos"]} entradas '
    f'somente pelo critério de EBITDA, o subconjunto da Tabela 12, a cobertura alcança {f3(ps2["auc_COB"])} e o escore '
    f'{f3(ps2["auc_F"])}. Uma vez observado o primeiro exercício de EBITDA negativo, a capacidade de antecipar o segundo é, '
    f'portanto, baixa para todos os indicadores, e a vantagem da cobertura de juros no horizonte de um ano decorre sobretudo de '
    f'identificar as firmas que já têm EBITDA negativo.')
assert abs(ps2['auc_COB'] - 0.592) < 0.0005
add(op='inserir_apos', ancora='Duas explicações poderiam ser aventadas para o desempenho inferior', modelo='Duas explicações poderiam ser aventadas',
    textos=[par_pers])
lin = [['Escore ou métrica', 'AUC', 'Diferença para F', 'IC 95%', 'p bootstrap']]
for o, rot in [(ps, f'Segundo exercício de EBITDA negativo ({ps["eventos"]} entradas)'),
               (ps2, f'Somente pelo critério de EBITDA ({ps2["eventos"]} entradas)')]:
    lin.append([rot, '', '', '', ''])
    lin.append(['Componentes principais (F)', f3(o['auc_F']), '—', '—', '—'])
    for m in ['COB', 'ROA', 'PLS', 'GB']:
        d_ = o['dif_' + m]; lin.append([nome[m], f3(o['auc_' + m]), s3(d_[0]), ic(d_[1], d_[2]), pb(d_[3])])
add(op='tabela_apos', ancora='A queda para 0,592 responde a uma pergunta concreta', modelo_legenda='Tabela A.3 – ',
    legenda='Tabela {TAB:persist} – Previsão de um segundo exercício de EBITDA negativo, observações com EBITDA negativo em t',
    linhas=lin,
    fonte=f'Fonte: elaboração própria. Observações da amostra de um ano com EBITDA negativo em t: {ps["n"]} firma-anos de '
          f'{ps["firmas"]} firmas. Evento: entrada em t + 1 pelo critério de EBITDA negativo por dois exercícios consecutivos; no '
          f'segundo bloco, apenas as entradas que satisfazem somente esse critério. Entradas apenas por outros critérios são '
          f'excluídas. Predições fora da amostra da Tabela 9, sem reestimação; intervalos e p-valores por bootstrap agrupado por '
          f'firma, com 2.000 reamostragens.')
add(op='inserir_apos', ancora='Fonte: elaboração própria. Observações da amostra de um ano com EBITDA negativo em t',
    modelo='Duas explicações poderiam ser aventadas', textos=[FRASE_COMP.replace('A segunda explicação é de composição',
                                                                                  'A segunda explicação para o desempenho inferior nessa rota é de composição')])
add(op='substituir', antigo='com alavancagem de 0,425 e liquidez de 0,944, e ali o escore acompanha as melhores alternativas.',
    novo='com alavancagem de 0,425 e liquidez de 0,944, e ali nenhuma desvantagem do escore é distinguível.')

# ------------------------------------------------------------------ 6.7: decisão líquida e Tabela 15
sens = [G3[1][m][80]['sens'] for m in ['GB', 'COB', 'PLS', 'ROA', 'F', 'BA']]
add(op='substituir',
    antigo=', e a decisão líquida sob razão de custo de dez para um é positiva em todos os modelos, de 0,003 para o escore sintético a '
           '0,011 para a referência não linear.',
    novo=f'. Nas firmas de teste, a sensibilidade observada fica entre {f3(min(sens))} e {f3(max(sens))}. A decisão líquida usa outro '
         f'limiar: com razão de custo de dez para um, ela é calculada como VP/N − (FP/N) × pt/(1 − pt), com pt = 1/11, sinalizando os '
         f'firma-anos com probabilidade prevista igual ou superior a 1/11, sobre as predições fora da amostra de todas as partições '
         f'reunidas. Nesse limiar, ela é positiva em todos os modelos, de {f3(G3[1]["F"]["nb10"])} para o escore sintético a '
         f'{f3(G3[1]["GB"]["nb10"])} para a referência não linear. No limiar de 80% de sensibilidade das demais colunas, seria de '
         f'{s3(nb[(1, "F")])} para o escore sintético e de {s3(nb[(1, "COB")])} para a cobertura de juros.')
add(op='substituir', antigo='Inclinação de calibração com valor ideal unitário.',
    novo='Inclinação e intercepto de calibração com valores ideais 1 e 0. Sensibilidade observada nas firmas de teste.')
add(op='substituir', antigo='Decisão líquida por firma-ano, sob razão de custo de dez para um; a de não sinalizar ninguém é zero.',
    novo='Decisão líquida por firma-ano, VP/N − (FP/N) × pt/(1 − pt), com pt = 1/11 (razão de custo de dez para um), sinalizando os '
         'firma-anos com probabilidade prevista de pelo menos 1/11, sobre as predições fora da amostra de todas as partições '
         'reunidas; a de não sinalizar ninguém é zero.')
ordem15 = ['GB', 'COB', 'PLS', 'ROA', 'F', 'BA']
add(op='inserir_coluna', tabela='AUC precisão-revocação', apos_coluna=3,
    valores=['Intercepto de calibração'] + [s3(G3[1][m]['intercepto']) for m in ordem15] + ['—'])
add(op='inserir_coluna', tabela='AUC precisão-revocação', apos_coluna=4,
    valores=['Sensibilidade no teste'] + [f3(G3[1][m][80]['sens']) for m in ordem15] + ['—'])
add(op='celula', tabela='AUC precisão-revocação', linha='Modelo', coluna=9, antigo='Decisão líquida 10:1', novo='Decisão líquida 10:1, limiar 1/11')
add(op='larguras', tabela='AUC precisão-revocação', larguras=[1491, 860, 820, 860, 900, 900, 900, 720, 900, 920])

# ------------------------------------------------------------------ 6.8: calendário e saídas
add(op='paragrafo', inicio='A segunda linha responde à questão de calendário',
    novo=f'A segunda linha responde à questão de calendário da subseção 4.6. No horizonte de um ano, {cal["n"]} entradas envolvem '
         f'recuperação judicial em t + 1, {cal["so_rj"]} exclusivamente por ela e {cal["n"] - cal["so_rj"]} junto com um critério '
         f'contábil. A data do primeiro documento da recuperação foi comparada com a data de entrega da primeira versão das '
         f'demonstrações de t à CVM: em {cal["anteriores"]} delas, {cal["anteriores_so_rj"]} exclusivas por recuperação, o documento '
         f'antecede a divulgação, e a previsão teria acesso a informação posterior ao seu instante nominal. Em {n_and} das '
         f'{cal["n"]}, o primeiro documento disponível trata do andamento do processo, e a data registrada é posterior ao '
         f'ajuizamento; para essas, a comparação é apenas um limite, que a exclusão das {cal["n"]} entradas cobre. Excluídas as '
         f'{cal["n"]} entradas, o escore sintético alcança {f3(c20["F"])} e a cobertura de juros {f3(c20["COB"])}; excluídas apenas '
         f'as {cal["anteriores"]}, {f3(c4["F"])} e {f3(c4["COB"])}. A desvantagem do escore não diminui em nenhum dos casos, o que '
         f'indica que a capacidade de antecipação reportada não decorre do calendário de divulgação.')
add(op='substituir', antigo='As 44 saídas associadas a dificuldade financeira pelo cadastro, 22,0% do total, incluem',
    novo='As 44 saídas associadas a dificuldade financeira pelo cadastro, 22,0% do total, somam as 28 recuperações judiciais, as 12 '
         'falências ou liquidações e 4 cancelamentos de ofício contados entre os outros motivos, e incluem')
T5 = 'Somente a primeira entrada de cada firma'; R5 = 'Excluídas as entradas exclusivamente por recuperação judicial'
for col, ant, nv in [(1, '5.026', mil(c20['n'])), (2, '138', str(c20['eventos'])), (3, '0,758', f3(c20['F'])), (4, '0,877', f3(c20['PLS'])),
                     (5, '0,899', f3(c20['COB'])), (6, '0,873', f3(c20['ROA']))]:
    add(op='celula', tabela=T5, linha=R5, coluna=col, antigo=ant, novo=nv)
add(op='celula', tabela=T5, linha=R5, coluna=0, antigo=R5, novo=f'Excluídas as {cal["n"]} entradas que envolvem recuperação judicial')

# ------------------------------------------------------------------ conclusão
add(op='paragrafo', inicio='A contribuição está em mostrar que essa conclusão agregada',
    novo=f'A contribuição está em mostrar que essa conclusão agregada é produzida por um dos três tipos de entrada. Decomposto o evento '
         f'pelo critério que o define, o escore fica muito atrás apenas nas entradas por EBITDA negativo por dois exercícios '
         f'consecutivos, com 0,647 contra 0,973 da cobertura de juros em um ano, contraste em boa parte mecânico, e 0,377 contra 0,522 '
         f'em dois anos, horizonte em que a ordenação do escore se inverte. Mantidos fixos os modelos, essas {g1[0]["n"]} entradas '
         f'respondem por {f3(g1[0]["contrib"])} ponto da diferença agregada de {f3(dc1["total"])} ponto entre a cobertura de juros e o '
         f'escore, e os demais grupos, somados, por {s3(dc1["sem_ebitda_puro"])} ponto. Nas entradas por patrimônio líquido negativo '
         f'e por recuperação judicial, nenhuma diferença contra as razões isoladas é estatisticamente distinguível, o que não '
         f'demonstra equivalência: com {n_pl} e {n_rj} entradas exclusivas em um ano, os intervalos ainda admitem diferenças '
         f'relevantes nas duas direções, sobretudo no caso da recuperação judicial. Retiradas as entradas por EBITDA negativo, a '
         f'vantagem da agregação supervisionada deixa de ser distinguível.')
add(op='substituir', antigo='em conclusão que não depende do esquema de avaliação.',
    novo='em conclusão que não depende do esquema de avaliação e que vale também para a entrada em até dois anos entre todas as '
         'firmas fora da vulnerabilidade.')
add(op='substituir', antigo='As firmas que caminham para o prejuízo operacional apresentam, no momento da previsão, alavancagem mediana de 0,213 contra 0,326 das que não entram e liquidez',
    novo='As firmas que caminham para o EBITDA negativo persistente apresentam, no momento da previsão, alavancagem mediana de 0,213 contra 0,326 das que não entram e liquidez')

json.dump(A_, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alteracoes_v7.json'), 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)
print(len(A_), 'alteracoes ->', 'alteracoes_v7.json', '| palavras no resumo:', len(RESUMO.split()), '| abstract:', len(ABSTRACT.split()))
