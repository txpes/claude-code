# Defesa: material separado do artigo

A base do trabalho é a **v8 do artigo**, que não muda por causa deste material:

- `envio/Artigo_Fragilidade_Financeira_v8.docx` (sha256 `b58c2373…c974b`) e `artigo/Artigo_Fragilidade_Financeira_v8.pdf`;
- gerada no commit `e05e029` pelo pipeline `codigo/executar.sh` (dezenove scripts) e por `revisao/alteracoes_v8.py`.

Tudo o que é preparação para a defesa fica nesta pasta e não entra no pipeline do artigo:

| Arquivo | O que é |
|---|---|
| `Perguntas_da_banca.md` / `.docx` / `.pdf` | Perguntas prováveis da banca, com respostas curtas e a seção da v8 onde está cada ponto |
| `20_indices_alternativos.py` | Média simples dos oito indicadores e Z'' de Altman, no mesmo protocolo do artigo; roda na pasta de saída do `executar.sh`, porque lê o `blocoA.pkl` da execução base |
| `indices_alternativos.pkl` | Resultados do script acima |

Decisão do autor (16/12/2026): os índices alternativos ficam só para a defesa e não entram no artigo.
