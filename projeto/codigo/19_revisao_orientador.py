"""Análises pedidas na segunda rodada do orientador (novembro de 2026).

A. Decomposição aditiva da diferença de AUC entre a cobertura de juros e o escore por componentes principais, por grupos
   mutuamente exclusivos de entradas (os três critérios isolados e as sobreposições). Modelos e não eventos ficam fixos:
   com p_i a fração de não eventos abaixo da entrada i (empates contam meio), AUC = média de p_i, e a diferença agregada é
   a soma, sobre os grupos, de (1/n1) * soma_{i no grupo} [p_i(COB) - p_i(F)]. A soma das contribuições reproduz a
   diferença agregada. Intervalos por bootstrap agrupado por firma sobre as predições fora da amostra, sem reestimar
   modelos.
B. Persistência do EBITDA negativo: entre as observações com EBITDA negativo em t, AUC do escore, da cobertura de juros e
   do retorno sobre ativos para prever um segundo exercício de EBITDA negativo (entrada pelo critério de EBITDA em t+1).
C. Entrada em até dois anos entre todas as firmas fora da vulnerabilidade em t (horizonte cumulativo). Firmas que não
   entram em t+1 e saem do painel antes de t+2 têm desfecho desconhecido e são excluídas; a sensibilidade as trata como
   não evento. Exercícios até o último ano menos dois, para que todo desfecho seja observável.
D. Calendário das entradas por recuperação judicial no horizonte de um ano: data do primeiro documento da recuperação
   contra a data de divulgação da primeira versão da DFP de t (dados/datas_divulgacao_dfp.csv), para as entradas que
   envolvem recuperação, inclusive as que também satisfazem critério contábil; sensibilidade excluindo-as.
E. Decisão líquida da Tabela 15 também no limiar operacional (sensibilidade de 80% no treino)."""
import pandas as pd, numpy as np, pickle, warnings, os
from sklearn.cross_decomposition import PLSRegression
from sklearn.ensemble import HistGradientBoostingClassifier
import statsmodels.api as sm
warnings.filterwarnings('ignore')
exec(open('01_pipeline_sem_vazamento.py').read().split("out = {}")[0])
A = pickle.load(open('blocoA.pkl', 'rb'))
B = 2000
R = {}

for h in (1, 2):
    for k in ['crit_b', 'crit_c', 'crit_d_entry']:
        P[f'{k}_h{h}'] = P.groupby('CD_CVM')[k].shift(-h); P.loc[P[f'a{h}'] != P.ano + h, f'{k}_h{h}'] = np.nan


def tipos(E, h):
    Ec = E[['CD_CVM', 'ano']].merge(P[['CD_CVM', 'ano'] + [f'{k}_h{h}' for k in ['crit_b', 'crit_c', 'crit_d_entry']]],
                                    on=['CD_CVM', 'ano'], how='left')
    return ((Ec[f'crit_c_h{h}'] == 1).values, (Ec[f'crit_b_h{h}'] == 1).values, (Ec[f'crit_d_entry_h{h}'] == 1).values)


def posicoes(s_ev, s_ne, peso_ne=None):
    """fração (ponderada) de não eventos abaixo de cada evento, empates contam meio"""
    o = np.argsort(s_ne, kind='mergesort'); sv = s_ne[o]
    w = np.ones(len(sv)) if peso_ne is None else peso_ne[o]
    cw = np.concatenate([[0.], np.cumsum(w)])
    lo = np.searchsorted(sv, s_ev, 'left'); hi = np.searchsorted(sv, s_ev, 'right')
    return (cw[lo] + .5 * (cw[hi] - cw[lo])) / cw[-1]


def auc(x, y):
    r = pd.Series(x).rank().values; n1 = int(y.sum())
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def delong(pa, pb, y):
    from scipy.stats import norm
    m = int(y.sum()); n = len(y) - m
    P1, N1, P2, N2 = pa[y == 1], pa[y == 0], pb[y == 1], pb[y == 0]
    a1 = np.array([(np.sum(N1 < x) + .5 * np.sum(N1 == x)) / n for x in P1]); a2 = np.array([(np.sum(P1 > t) + .5 * np.sum(P1 == t)) / m for t in N1])
    b1 = np.array([(np.sum(N2 < x) + .5 * np.sum(N2 == x)) / n for x in P2]); b2 = np.array([(np.sum(P2 > t) + .5 * np.sum(P2 == t)) / m for t in N2])
    S = np.cov(np.vstack([a1, b1])) / m + np.cov(np.vstack([a2, b2])) / n
    v = S[0, 0] + S[1, 1] - 2 * S[0, 1]
    z = (b1.mean() - a1.mean()) / np.sqrt(v) if v > 0 else 0
    return 2 * (1 - norm.cdf(abs(z)))


def boot_dif(a, b, y, firms, seed=7):
    rg = np.random.default_rng(seed); u = np.array(sorted(set(firms))); idx = {f: np.where(firms == f)[0] for f in u}; d = []
    for _ in range(B):
        ii = np.concatenate([idx[f] for f in rg.choice(u, len(u), replace=True)]); yy = y[ii]
        if yy.sum() < 4 or yy.sum() == len(yy): continue
        d.append(auc(b[ii], yy) - auc(a[ii], yy))
    d = np.array(d); p = max(2 * min((d <= 0).mean(), (d >= 0).mean()), 1 / len(d))
    return auc(b, y) - auc(a, y), np.percentile(d, 2.5), np.percentile(d, 97.5), p


# ------------------------------------------------------------------ A. decomposição aditiva da diferença de AUC
GRUPOS = [('Somente EBITDA', (1, 0, 0)), ('Somente patrimônio negativo', (0, 1, 0)), ('Somente recuperação judicial', (0, 0, 1)),
          ('EBITDA e patrimônio negativo', (1, 1, 0)), ('EBITDA e recuperação judicial', (1, 0, 1)),
          ('Patrimônio negativo e recuperação judicial', (0, 1, 1)), ('Os três critérios', (1, 1, 1))]
R['decomp'] = {}
for h in (1, 2):
    E, y, pred = A[h]['ref']; c_, b_, d_ = tipos(E, h); firms = E.CD_CVM.values
    ev = np.where(y == 1)[0]; ne = np.where(y == 0)[0]; n1 = len(ev)
    g_ev = np.array([GRUPOS.index(next(g for g in GRUPOS if g[1] == (int(c_[i]), int(b_[i]), int(d_[i])))) for i in ev])
    out = {'n1': n1, 'n0': len(ne)}
    for alt in ['COB', 'ROA', 'PLS']:
        pF = posicoes(pred['F'][ev], pred['F'][ne]); pA = posicoes(pred[alt][ev], pred[alt][ne])
        contrib = np.array([(pA[g_ev == g] - pF[g_ev == g]).sum() / n1 for g in range(len(GRUPOS))])
        auc_g = [(pF[g_ev == g].mean() if (g_ev == g).any() else np.nan, pA[g_ev == g].mean() if (g_ev == g).any() else np.nan)
                 for g in range(len(GRUPOS))]
        assert abs(contrib.sum() - (auc(pred[alt], y) - auc(pred['F'], y))) < 1e-9
        # bootstrap agrupado por firma, predições fixas
        rg = np.random.default_rng(7); u = np.array(sorted(set(firms))); cnt = {f: 0 for f in u}
        fid = {f: k for k, f in enumerate(u)}; fe = np.array([fid[f] for f in firms])
        draws = []
        for _ in range(B):
            m = np.bincount(rg.choice(len(u), len(u), replace=True), minlength=len(u)).astype(float)
            w = m[fe]; we, wn = w[ev], w[ne]
            if we.sum() < 4: continue
            qF = posicoes(pred['F'][ev], pred['F'][ne], wn); qA = posicoes(pred[alt][ev], pred[alt][ne], wn)
            draws.append([(we[g_ev == g] * (qA - qF)[g_ev == g]).sum() / we.sum() for g in range(len(GRUPOS))])
        draws = np.array(draws); tot = draws.sum(axis=1)
        out[alt] = {'grupos': [dict(nome=GRUPOS[g][0], n=int((g_ev == g).sum()), auc_F=auc_g[g][0], auc_alt=auc_g[g][1],
                                    contrib=contrib[g], lo=np.percentile(draws[:, g], 2.5), hi=np.percentile(draws[:, g], 97.5))
                               for g in range(len(GRUPOS))],
                    'total': contrib.sum(), 'total_lo': np.percentile(tot, 2.5), 'total_hi': np.percentile(tot, 97.5),
                    'sem_ebitda_puro': contrib.sum() - contrib[0],
                    'sem_ebitda_puro_ic': (np.percentile(tot - draws[:, 0], 2.5), np.percentile(tot - draws[:, 0], 97.5))}
    R['decomp'][h] = out
    print(f'\n=== A. decomposição da diferença de AUC, h={h} ({n1} entradas, {len(ne)} não eventos) ===')
    for alt in ['COB', 'ROA', 'PLS']:
        o = out[alt]; print(f'{alt} − F: total {o["total"]:+.3f} [{o["total_lo"]:+.3f}; {o["total_hi"]:+.3f}]  sem EBITDA puro {o["sem_ebitda_puro"]:+.3f}')
        for g in o['grupos']:
            print(f'   {g["nome"]:44s} n={g["n"]:3d}  F {g["auc_F"]:.3f}  {alt} {g["auc_alt"]:.3f}  contrib {g["contrib"]:+.3f} [{g["lo"]:+.3f}; {g["hi"]:+.3f}]')

# ------------------------------------------------------------------ B. persistência do EBITDA negativo
E, y, pred = A[1]['ref']; c_, b_, d_ = tipos(E, 1); neg = (E.EBITDA < 0).values; firms = E.CD_CVM.values
R['persist'] = {}
for nome, evento in [('entrada pelo critério de EBITDA', c_), ('somente pelo critério de EBITDA', c_ & ~b_ & ~d_)]:
    k = neg & ((y == 0) | ((y == 1) & evento)); yk = y[k]
    o = dict(n=int(k.sum()), firmas=int(pd.Series(firms[k]).nunique()), eventos=int(yk.sum()),
             firmas_ev=int(pd.Series(firms[k][yk == 1]).nunique()), outras_entradas=int((neg & (y == 1) & ~evento).sum()))
    for m in ['F', 'COB', 'ROA', 'PLS', 'GB']: o['auc_' + m] = auc(pred[m][k], yk)
    for m in ['COB', 'ROA', 'PLS', 'GB']: o['dif_' + m] = boot_dif(pred['F'][k], pred[m][k], yk, firms[k])
    o['dif_COB_ROA'] = boot_dif(pred['ROA'][k], pred['COB'][k], yk, firms[k])
    R['persist'][nome] = o
    print(f'\n=== B. EBITDA negativo em t, evento: {nome} === n={o["n"]} firmas={o["firmas"]} eventos={o["eventos"]} '
          f'(firmas com evento {o["firmas_ev"]}; outras entradas excluídas {o["outras_entradas"]})')
    print('   AUC ' + ' | '.join(f'{m} {o["auc_" + m]:.3f}' for m in ['F', 'COB', 'ROA', 'PLS', 'GB']))
    for m in ['COB', 'ROA', 'PLS', 'GB']:
        dd = o['dif_' + m]; print(f'   {m} − F {dd[0]:+.3f} [{dd[1]:+.3f}; {dd[2]:+.3f}] p={dd[3]:.3f}')
    dd = o['dif_COB_ROA']; print(f'   COB − ROA {dd[0]:+.3f} [{dd[1]:+.3f}; {dd[2]:+.3f}]')

# ------------------------------------------------------------------ C. entrada em até dois anos (horizonte cumulativo)
ULT = int(P.ano.max())
base = P[(P.em_risco == 1) & P.V1.notna() & P[['X12', 'X22']].notna().all(axis=1) & (P.ano <= ULT - 2)].copy()
base['VC'] = np.where(base.V1 == 1, 1., np.where(base.V2.notna(), base.V2, np.nan))
censura = base[base.VC.isna()]
R['cumul'] = dict(base=len(base), censuradas=len(censura), firmas_censuradas=int(censura.CD_CVM.nunique()),
                  entradas_t1=int((base.V1 == 1).sum()), entradas_t2=int(((base.V1 == 0) & (base.V2 == 1)).sum()))


def run_alvo(E, yc, seed=1, k=5):
    E = E.reset_index(drop=True); fm = folds(P.CD_CVM.values, k, seed)
    P_fold = P.CD_CVM.map(fm).values; E_fold = E.CD_CVM.map(fm).values
    pred = {n: np.zeros(len(E)) for n in ['F', 'PLS', 'GB', 'BA']}
    for j in range(k):
        mu, sd, v1, q, _ = unsup_params(P[P_fold != j])
        tr, te = E[E_fold != j], E[E_fold == j]
        Ztr, Zte = apply_z(tr, mu, sd), apply_z(te, mu, sd); ytr = tr[yc].values.astype(int)
        pred['F'][E_fold == j] = Zte @ v1
        nc = choose_ncomp(Ztr, ytr, tr.CD_CVM.values, seed)
        pred['PLS'][E_fold == j] = PLSRegression(n_components=nc, scale=False).fit(Ztr, ytr).predict(Zte).ravel()
        g = HistGradientBoostingClassifier(max_depth=3, max_iter=200, learning_rate=.05, min_samples_leaf=40,
                                           l2_regularization=1., random_state=seed)
        pred['GB'][E_fold == j] = g.fit(Ztr, ytr).predict_proba(Zte)[:, 1]
        Btr = sm.add_constant(winsor_ba(tr, q), has_constant='add')
        Bte = sm.add_constant(winsor_ba(te, q), has_constant='add').reindex(columns=Btr.columns, fill_value=0.)
        pred['BA'][E_fold == j] = sm.Probit(ytr.astype(float), Btr).fit(disp=0, maxiter=300).predict(Bte).values
    pred['COB'] = -E.COB.values; pred['ROA'] = -E.ROA.values; pred['LC'] = -E.LC.values; pred['ALV'] = E.ALV.values
    return E, E[yc].values.astype(int), pred


for rot, Ec in [('principal', base[base.VC.notna()]), ('censuradas como não evento', base.assign(VC=base.VC.fillna(0.)))]:
    Ec, yc, pc_ = run_alvo(Ec, 'VC'); fc = Ec.CD_CVM.values
    o = dict(n=len(Ec), eventos=int(yc.sum()), firmas=int(Ec.CD_CVM.nunique()), F=auc(pc_['F'], yc))
    for m in ['GB', 'COB', 'PLS', 'ROA', 'BA', 'LC', 'ALV']:
        bd = boot_dif(pc_['F'], pc_[m], yc, fc)
        o[m] = (auc(pc_[m], yc),) + bd + ((min(1., bd[3] * 6) if m != 'PLS' else bd[3]), delong(pc_['F'], pc_[m], yc))
    R['cumul'][rot] = o
    print(f'\n=== C. entrada em até dois anos ({rot}): n={o["n"]} eventos={o["eventos"]} firmas={o["firmas"]} F={o["F"]:.3f}')
    for m in ['GB', 'COB', 'PLS', 'ROA', 'BA', 'LC', 'ALV']:
        v = o[m]; print(f'   {m:4s} {v[0]:.3f}  dif {v[1]:+.3f} [{v[2]:+.3f}; {v[3]:+.3f}] p={v[4]:.3f} p_aj={v[5]:.3f} DeLong={v[6]:.3f}')
    if rot == 'principal':
        cE = Ec                                                   # P ja traz os criterios em t+1 e t+2
        quando1 = (cE.V1 == 1).values
        cc = np.where(quando1, cE.crit_c_h1 == 1, cE.crit_c_h2 == 1); bb = np.where(quando1, cE.crit_b_h1 == 1, cE.crit_b_h2 == 1)
        dd = np.where(quando1, cE.crit_d_entry_h1 == 1, cE.crit_d_entry_h2 == 1)
        R['cumul']['puros'] = {}
        for nome, msk in [('EBITDA', cc & ~bb & ~dd), ('PL', bb & ~cc & ~dd), ('RJ', dd & ~bb & ~cc)]:
            kk = (yc == 0) | (msk & (yc == 1)); yk = yc[kk]
            r_ = dict(n=int(yk.sum()), F=auc(pc_['F'][kk], yk))
            for m in ['COB', 'PLS']: r_[m] = (auc(pc_[m][kk], yk),) + boot_dif(pc_['F'][kk], pc_[m][kk], yk, fc[kk])[:3]
            R['cumul']['puros'][nome] = r_
            print(f'   puras {nome}: n={r_["n"]} F {r_["F"]:.3f} COB {r_["COB"][0]:.3f} ({r_["COB"][1]:+.3f} [{r_["COB"][2]:+.3f}; {r_["COB"][3]:+.3f}]) '
                  f'PLS {r_["PLS"][0]:.3f} ({r_["PLS"][1]:+.3f} [{r_["PLS"][2]:+.3f}; {r_["PLS"][3]:+.3f}])')
print(f'   base {R["cumul"]["base"]} | desfecho desconhecido (saída antes de t+2 sem entrada em t+1): '
      f'{R["cumul"]["censuradas"]} obs de {R["cumul"]["firmas_censuradas"]} firmas | entradas em t+1 {R["cumul"]["entradas_t1"]}, em t+2 {R["cumul"]["entradas_t2"]}')

# ------------------------------------------------------------------ D. calendário das entradas que envolvem recuperação judicial
E, y, pred = A[1]['ref']; c_, b_, d_ = tipos(E, 1)
rj = pd.read_csv(U + 'rj_detectada_2025.csv')[['CD_CVM', 'DT_RJ', 'ano_rj', 'natureza_1o_doc']].drop_duplicates('CD_CVM')
dfp = pd.read_csv(U + 'datas_divulgacao_dfp.csv')
alvo = E[(y == 1) & d_][['CD_CVM', 'ano']].copy()
alvo['so_rj'] = (~c_ & ~b_)[(y == 1) & d_]
alvo = alvo.merge(rj, on='CD_CVM', how='left').merge(dfp[['CD_CVM', 'ano', 'dt_receb_primeira']], on=['CD_CVM', 'ano'], how='left')
alvo['dt_rj'] = pd.to_datetime(alvo.DT_RJ); alvo['dt_dfp'] = pd.to_datetime(alvo.dt_receb_primeira)
alvo['rj_em_t1'] = alvo.ano_rj == alvo.ano + 1
alvo['anterior'] = alvo.dt_rj < alvo.dt_dfp
alvo['dias'] = (alvo.dt_dfp - alvo.dt_rj).dt.days
R['cal'] = dict(n=len(alvo), so_rj=int(alvo.so_rj.sum()), com_datas=int(alvo[['dt_rj', 'dt_dfp']].notna().all(axis=1).sum()),
                anteriores=int(alvo.anterior.sum()), anteriores_so_rj=int((alvo.anterior & alvo.so_rj).sum()),
                tabela=alvo[['CD_CVM', 'ano', 'so_rj', 'DT_RJ', 'dt_receb_primeira', 'natureza_1o_doc', 'anterior', 'dias']])
print(f'\n=== D. calendário: {len(alvo)} entradas em t+1 envolvem recuperação judicial ({int(alvo.so_rj.sum())} só por ela); '
      f'datas recuperadas em {R["cal"]["com_datas"]}; primeiro documento da RJ anterior à DFP de t em {R["cal"]["anteriores"]} '
      f'({R["cal"]["anteriores_so_rj"]} só por RJ)')
print(alvo[['CD_CVM', 'ano', 'so_rj', 'DT_RJ', 'dt_receb_primeira', 'natureza_1o_doc', 'anterior', 'dias']].to_string(index=False))

fm = folds(P.CD_CVM.values, 5, 1); Pf = P.CD_CVM.map(fm).values
for rot, excl in [('sem as entradas com RJ', set(map(tuple, alvo[['CD_CVM', 'ano']].values))),
                  ('sem as entradas com RJ anterior à DFP', set(map(tuple, alvo.loc[alvo.anterior, ['CD_CVM', 'ano']].values)))]:
    keep = ~np.array([(a, b) in excl for a, b in zip(E.CD_CVM, E.ano)])
    Ek = E[keep].reset_index(drop=True); yk = Ek.V1.values.astype(int); Ekf = Ek.CD_CVM.map(fm).values
    kF = np.zeros(len(Ek)); kP = np.zeros(len(Ek))
    for j in range(5):
        mu, sd, v1, q, _ = unsup_params(P[Pf != j])
        tr, te = Ek[Ekf != j], Ek[Ekf == j]; Ztr, Zte = apply_z(tr, mu, sd), apply_z(te, mu, sd); ytr = tr.V1.values.astype(int)
        kF[Ekf == j] = Zte @ v1
        kP[Ekf == j] = PLSRegression(n_components=choose_ncomp(Ztr, ytr, tr.CD_CVM.values, 1), scale=False).fit(Ztr, ytr).predict(Zte).ravel()
    o = dict(excluidas=len(excl), n=len(Ek), eventos=int(yk.sum()), F=auc(kF, yk), PLS=auc(kP, yk), COB=auc(-Ek.COB.values, yk), ROA=auc(-Ek.ROA.values, yk))
    o['dif_COB'] = boot_dif(kF, -Ek.COB.values, yk, Ek.CD_CVM.values)
    R['cal'][rot] = o
    print(f'   {rot}: excluídas {o["excluidas"]} | n={o["n"]} eventos={o["eventos"]} F {o["F"]:.3f} PLS {o["PLS"]:.3f} COB {o["COB"]:.3f} '
          f'ROA {o["ROA"]:.3f} | COB − F {o["dif_COB"][0]:+.3f} [{o["dif_COB"][1]:+.3f}; {o["dif_COB"][2]:+.3f}]')

# ------------------------------------------------------------------ E. decisão líquida no limiar operacional
G = pickle.load(open('blocoG3.pkl', 'rb')); R['nb_op'] = {}
for h in (1, 2):
    for n in ['GB', 'COB', 'PLS', 'ROA', 'F', 'BA']:
        o = G[h][n][80]; tp = o['sinalizadas'] * o['vpp']; fp = o['sinalizadas'] * (1 - o['vpp'])
        R['nb_op'][(h, n)] = tp - fp * 0.1
    print(f'\n=== E. decisão líquida 10:1 no limiar de sensibilidade 80% (h={h}): ' +
          ' | '.join(f'{n} {R["nb_op"][(h, n)]:+.4f}' for n in ['GB', 'COB', 'PLS', 'ROA', 'F', 'BA']))
    print('   no limiar de probabilidade 1/11 (coluna da Tabela 15): ' + ' | '.join(f'{n} {G[h][n]["nb10"]:+.4f}' for n in ['GB', 'COB', 'PLS', 'ROA', 'F', 'BA']))

pickle.dump(R, open('revisao_orientador.pkl', 'wb'))
