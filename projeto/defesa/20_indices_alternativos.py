"""
Dois indices alternativos ao escore por componentes principais, para as perguntas previsiveis da banca.

  M8  - media simples dos oito indicadores pre-orientados e padronizados com os parametros do treino: a agregacao
        nao supervisionada mais ingenua, com pesos iguais;
  Z2  - Z'' de Altman (1995), versao para mercados emergentes e empresas nao industriais, com os pesos fixos
        publicados: 6,56 X1 + 3,26 X2 + 6,72 X3 + 1,05 X4, em que X1 = capital de giro / ativo, X2 = lucros retidos /
        ativo, X3 = EBIT / ativo e X4 = patrimonio liquido / passivo. Sinal trocado, para que valores maiores indiquem
        mais fragilidade. Nenhum parametro vem do desfecho; Z2w winsoriza cada razao por ano em 1% e 99%, com os quantis
        das firmas de treino, como no modelo de Brito e Assaf Neto.

Mesmo protocolo do script 16: particao por firma em cinco grupos, atribuicao de referencia (semente 1) e dez atribuicoes,
mesma amostra comum da Tabela 9, bootstrap agrupado por firma com 2.000 reamostragens e predicoes fixas, subconjuntos puros.
Grava indices_alternativos.pkl.

Material só da defesa: não faz parte do pipeline do artigo (codigo/executar.sh) nem da v8. Roda dentro da pasta de saída do
executar.sh, porque lê o blocoA.pkl da execução base:
    cd <pasta do executar.sh> && DADOS=<pasta dos paineis> python <repositorio>/projeto/defesa/20_indices_alternativos.py
"""
import os, pickle, warnings
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')

U = os.environ.get('DADOS', 'dados').rstrip('/') + '/'
IND = ['LC', 'CG', 'ALV', 'CP', 'COB', 'FCO', 'ROA', 'EBITDA']
NEG = ['LC', 'CG', 'COB', 'FCO', 'ROA', 'EBITDA']
ZX = ['Z1', 'Z2', 'Z3', 'Z4']
ZW = np.array([6.56, 3.26, 6.72, 1.05])

pc = pd.read_csv(U + 'painel_completo.csv'); pt = pd.read_csv(U + 'painel_transicao.csv'); pi = pd.read_csv(U + 'painel_inputs.csv')
m = pc[['CD_CVM', 'ano']].merge(pi, on=['CD_CVM', 'ano'], how='left')
P = pc.copy()
P['X12'] = ((m.RES_LUCRO.fillna(0) + m.LUC_ACUM.fillna(0)) / m.ATIVO_TOTAL).values
P['X22'] = np.where(m.RECEITA_LIQ.isna() | (m.RECEITA_LIQ == 0), np.nan,
                    ((m.CAIXA.fillna(0) + m.APLIC_FIN.fillna(0) - m.DIVIDA_CP.fillna(0)) / m.RECEITA_LIQ)).astype(float)
P['Z1'] = ((m.ATIVO_CIRC - m.PASSIVO_CIRC) / m.ATIVO_TOTAL).values
P['Z2'] = P['X12']
P['Z3'] = (m.EBIT / m.ATIVO_TOTAL).values
P['Z4'] = (m.PATR_LIQUIDO / (m.ATIVO_TOTAL - m.PATR_LIQUIDO)).values
P = P.merge(pt.drop(columns=['DENOM_CIA']), on=['CD_CVM', 'ano']).sort_values(['CD_CVM', 'ano']).reset_index(drop=True)
for h in (1, 2):
    P[f'V{h}'] = P.groupby('CD_CVM')['V_entrada'].shift(-h)
    P[f'a{h}'] = P.groupby('CD_CVM')['ano'].shift(-h)
    P.loc[P[f'a{h}'] != P.ano + h, f'V{h}'] = np.nan
    for k in ['crit_b', 'crit_c', 'crit_d_entry']:
        P[f'{k}_h{h}'] = P.groupby('CD_CVM')[k].shift(-h); P.loc[P[f'a{h}'] != P.ano + h, f'{k}_h{h}'] = np.nan
P['r2'] = (P.em_risco == 1) & (P.groupby('CD_CVM')['em_risco'].shift(-1) == 1) & (P.a1 == P.ano + 1)


def auc(x, y):
    r = pd.Series(x).rank().values; n1 = int(y.sum())
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


EXCLUIDOS_2026_10 = {80187, 80195, 80217}   # mesma regra de particao dos scripts 01 e 16

def folds(firms, k, seed):
    u = set(firms)
    if len(u) == P.CD_CVM.nunique():
        u = u | EXCLUIDOS_2026_10
    u = np.array(sorted(u)); rg = np.random.default_rng(seed); rg.shuffle(u)
    return {f: i % k for i, f in enumerate(u)}


def orient(df):
    X = df[IND].astype(float).copy(); X[NEG] = -X[NEG]; return X


def boot(a, b, y, f, B=2000, seed=7, minimo=5):
    rg = np.random.default_rng(seed); u = np.array(sorted(set(f))); idx = {x: np.where(f == x)[0] for x in u}; d = []
    for _ in range(B):
        s = rg.choice(u, len(u), replace=True); ii = np.concatenate([idx[x] for x in s]); yy = y[ii]
        if yy.sum() < minimo or yy.sum() == len(yy): continue
        d.append(auc(b[ii], yy) - auc(a[ii], yy))
    d = np.array(d); p = max(2 * min((d <= 0).mean(), (d >= 0).mean()), 1 / len(d))
    return auc(b, y) - auc(a, y), np.percentile(d, 2.5), np.percentile(d, 97.5), p


def run(h, seed, k=5):
    yc = f'V{h}'
    if h == 1: E = P[(P.em_risco == 1) & P[yc].notna() & P[['X12', 'X22']].notna().all(axis=1)].copy()
    else:      E = P[P.r2 & P[yc].notna() & P[['X12', 'X22']].notna().all(axis=1)].copy()
    E = E.reset_index(drop=True)
    fm = folds(P.CD_CVM.values, k, seed)
    P_fold = P.CD_CVM.map(fm).values; E_fold = E.CD_CVM.map(fm).values
    pred = {n: np.zeros(len(E)) for n in ['M8', 'Z2w']}
    for j in range(k):
        Ptr = P[P_fold != j]; te = E[E_fold == j]
        X = orient(Ptr); mu, sd = X.mean(), X.std(ddof=1)
        pred['M8'][E_fold == j] = ((orient(te) - mu) / sd).values.mean(axis=1)
        Zte = te[ZX].astype(float).copy()
        for c in ZX:
            q = Ptr.groupby('ano')[c].quantile([.01, .99]).unstack()
            lo = te.ano.map(q[0.01]).fillna(Zte[c].min()); hi = te.ano.map(q[0.99]).fillna(Zte[c].max())
            Zte[c] = Zte[c].clip(lo.values, hi.values)
        pred['Z2w'][E_fold == j] = -(Zte.values @ ZW)
    pred['Z2'] = -(E[ZX].astype(float).values @ ZW)
    return E, E[yc].values.astype(int), pred


A = pickle.load(open('blocoA.pkl', 'rb'))
OUT = {}
for h in (1, 2):
    res = {n: [] for n in ['M8', 'Z2', 'Z2w']}
    for s in range(1, 11):
        E, y, pred = run(h, s)
        for n in res: res[n].append(auc(pred[n], y))
        if s == 1: ref = (E, y, pred)
    E, y, pred = ref
    Ea, ya, pa = A[h]['ref']
    assert len(Ea) == len(E) and (Ea.CD_CVM.values == E.CD_CVM.values).all() and (Ea.ano.values == E.ano.values).all()
    pred.update({m_: pa[m_] for m_ in ['F', 'PLS', 'COB', 'ROA', 'GB', 'BA']})
    firms = E.CD_CVM.values
    o = dict(n=len(y), ev=int(y.sum()), ref={m_: auc(pred[m_], y) for m_ in pred},
             media={m_: float(np.mean(v)) for m_, v in res.items()}, dp={m_: float(np.std(v, ddof=1)) for m_, v in res.items()})
    o['cmp'] = {f'{b} vs {a}': boot(pred[a], pred[b], y, firms) for a, b in
                [('F', 'M8'), ('M8', 'COB'), ('M8', 'ROA'), ('F', 'Z2'), ('Z2', 'COB'), ('F', 'Z2w'), ('Z2w', 'COB'), ('BA', 'Z2w')]}
    b_, c_, d_ = (E[f'crit_b_h{h}'] == 1).values, (E[f'crit_c_h{h}'] == 1).values, (E[f'crit_d_entry_h{h}'] == 1).values
    o['puros'] = {}
    for nome, msk in {'EBITDA puras': c_ & ~b_ & ~d_, 'PL puras': b_ & ~c_ & ~d_, 'RJ puras': d_ & ~b_ & ~c_}.items():
        kk = (y == 0) | (msk & (y == 1)); yk = y[kk]
        r = dict(n=int(yk.sum()), auc={m_: auc(pred[m_][kk], yk) for m_ in ['F', 'M8', 'Z2', 'Z2w', 'COB']})
        for a, b in [('M8', 'COB'), ('Z2w', 'COB'), ('F', 'M8'), ('F', 'Z2w')]:
            r[f'{b} vs {a}'] = boot(pred[a][kk], pred[b][kk], yk, firms[kk], minimo=4)
        o['puros'][nome] = r
    OUT[h] = o

pickle.dump(OUT, open('indices_alternativos.pkl', 'wb'))
for h in (1, 2):
    o = OUT[h]
    print(f'\n{"=" * 70}\nh={h} | {o["n"]} obs, {o["ev"]} entradas\n{"=" * 70}')
    print('atribuicao de referencia:', ' '.join(f'{m_} {v:.3f}' for m_, v in o['ref'].items()))
    print('media de dez atribuicoes:', ' '.join(f'{m_} {o["media"][m_]:.3f} ({o["dp"][m_]:.3f})' for m_ in o['media']))
    for k, (d, lo, hi, p) in o['cmp'].items(): print(f'  {k:12s} {d:+.3f} [{lo:+.3f}; {hi:+.3f}] p={p:.3f}')
    for nome, r in o['puros'].items():
        print(f'  {nome:13s} n={r["n"]:3d} ' + ' '.join(f'{m_} {v:.3f}' for m_, v in r['auc'].items()))
        for k in [x for x in r if ' vs ' in x]:
            print(f'      {k:12s} {r[k][0]:+.3f} [{r[k][1]:+.3f}; {r[k][2]:+.3f}] p={r[k][3]:.3f}')
