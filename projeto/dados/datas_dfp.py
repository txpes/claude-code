"""Data de divulgação das demonstrações anuais (DFP) de cada companhia e exercício, a partir dos arquivos da CVM.

Para cada CD_CVM e exercício, guarda a data de recebimento da primeira versão entregue (DT_RECEB da menor VERSAO) e a da
última versão. Usada na conferência do calendário informacional (script 19): uma entrada por recuperação judicial em t+1
só antecipa informação se o primeiro documento da recuperação for anterior à divulgação das demonstrações de t.
Uso: python datas_dfp.py <pasta com dfp_cia_aberta_AAAA.zip> <saída.csv>"""
import sys, zipfile, io, csv, glob, os

raw, saida = sys.argv[1:3]
reg = {}
for f in sorted(glob.glob(os.path.join(raw, 'dfp_cia_aberta_*.zip'))):
    ano = os.path.basename(f)[15:19]
    z = zipfile.ZipFile(f)
    nome = f'dfp_cia_aberta_{ano}.csv'
    if nome not in z.namelist():
        continue
    texto = io.TextIOWrapper(z.open(nome), encoding='latin-1')
    for r in csv.DictReader(texto, delimiter=';'):
        try:
            cd, exerc, versao, receb = int(r['CD_CVM']), int(r['DT_REFER'][:4]), int(r['VERSAO']), r['DT_RECEB'][:10]
        except (KeyError, ValueError):
            continue
        k = (cd, exerc)
        a = reg.setdefault(k, {'v_min': versao, 'dt_primeira': receb, 'v_max': versao, 'dt_ultima': receb})
        if versao < a['v_min'] or (versao == a['v_min'] and receb < a['dt_primeira']):
            a['v_min'], a['dt_primeira'] = versao, receb
        if versao > a['v_max']:
            a['v_max'], a['dt_ultima'] = versao, receb
with open(saida, 'w', newline='', encoding='utf-8') as fo:
    w = csv.writer(fo)
    w.writerow(['CD_CVM', 'ano', 'dt_receb_primeira', 'versao_primeira', 'dt_receb_ultima', 'versao_ultima'])
    for (cd, exerc), a in sorted(reg.items()):
        w.writerow([cd, exerc, a['dt_primeira'], a['v_min'], a['dt_ultima'], a['v_max']])
print(len(reg), 'pares companhia-exercício ->', saida)
