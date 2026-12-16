# Perguntas prováveis da banca

Preparação para a defesa. Seções e tabelas da versão 8 do artigo; números fora da amostra, na atribuição de referência, salvo indicação. As perguntas estão na ordem de risco, da mais difícil para a mais tranquila.

**A mensagem em duas frases.** No agregado, o escore por componentes principais perde para as melhores razões isoladas: 0,763 contra 0,894 da cobertura de juros. Essa desvantagem vem quase toda de um tipo de entrada, o EBITDA negativo por dois exercícios, e é coerente com a composição do escore, que pesa sobretudo estrutura patrimonial.

## 1. As perguntas difíceis

**“O resultado central não é quase tautológico? O critério de EBITDA exige EBITDA negativo já em t, e a cobertura e a margem EBITDA são preditores.”**

Em um ano, em boa parte é, e o texto diz isso. As 66 entradas só por EBITDA já têm EBITDA negativo em t, condição de 4,6% dos não eventos, e a margem EBITDA sozinha chega a 0,978 nelas. Por isso a evidência que eu uso é a outra: na entrada no segundo ano, quando a condição ainda não foi observada, o escore fica em 0,377, abaixo de 0,500, e o perfil dessas firmas explica o porquê (§6.5, Tabelas 12 e 15).

**“Então por que concluir contra a agregação? Sem as entradas por EBITDA, o índice vai bem.”**

É verdade: sem elas, o escore fica em 0,856 contra 0,831 da cobertura (Tabela A.4, médias de dez atribuições). Por isso a conclusão não é que agregar não serve, e sim que o valor de agregar depende da rota que se quer antecipar. O índice funciona bem para deterioração patrimonial e falha na rota que começa no resultado operacional de firmas pouco endividadas. Se a banca achar a frase da introdução forte demais (“a agregação não se justifica”), aceito qualificar.

**“Por que componentes principais, e não algo mais simples, como a média dos indicadores ou o Z de Altman?”**

Testei os dois depois da última versão, com o mesmo protocolo (script 20, ainda fora do artigo). A média simples dos oito indicadores chega a 0,782, um pouco acima do PCA (+0,019 [+0,003; +0,035]), mas fica 0,112 ponto atrás da cobertura [+0,065; +0,160] e 0,092 atrás do ROA. O Z'' de Altman, com os pesos publicados, chega a 0,744, sem diferença do PCA, e fica 0,150 atrás da cobertura [+0,095; +0,202]. As duas agregações repetem o padrão por rota: vão mal nas entradas por EBITDA (0,707 e 0,595, contra 0,973 da cobertura) e bem nas por patrimônio negativo, onde o Z'' chega a superar a cobertura (0,852 contra 0,787). A conclusão não depende da escolha do PCA.

**“O título e a contribuição se apoiam numa análise feita depois dos resultados.”**

Sim, e isso está declarado desde o resumo. A hipótese agregada, H2, foi formulada antes e é rejeitada; a decomposição é diagnóstica. O procedimento foi fixado para não permitir escolha conveniente: os três tipos são sempre reportados, com o número de entradas, e a decomposição não reestima nada (§4.5).

**“Com 11 entradas por recuperação judicial, o que dá para dizer?”**

Quase nada, e o texto assume isso. O intervalo da diferença contra a cobertura vai de −0,089 a +0,110, com amplitude de 0,199; ele é compatível com equivalência e com diferenças moderadas nas duas direções. É uma limitação real: o evento mais relevante economicamente é o que tem menos casos (§6.5 e §6.9).

**“Para que serve isso para um analista de crédito?”**

A utilidade está na triagem. Os 10% de firma-anos com maior risco previsto concentram 62,4% das entradas pela cobertura de juros e 46,3% pelo escore. Para capturar 80% das entradas, o escore sinaliza 44,3% dos firma-anos, contra 18,7% da cobertura. A decisão líquida é pequena em todos os modelos, de 0,003 a 0,011 por firma-ano, e quase nula no segundo ano, o que eu digo no texto (§6.7, Tabela 17 e Figura 5).

## 2. Teoria e construção do índice

**“A posição Ponzi de Minsky é cobertura de juros abaixo de 1. A própria teoria já não aponta para a cobertura?”**

Aponta, e isso é coerente com o resultado. Na leitura de Minsky, o que define a fragilidade é a relação entre o caixa gerado e o serviço da dívida, que é o que a cobertura mede. Um índice que pesa sobretudo estrutura patrimonial fica mais distante desse núcleo. A validação minskyana foi refeita sem a cobertura no escore e se mantém: 0,768, contra 0,781 com ela (§6.2 e Tabela A.1).

**“Se o primeiro componente explica só 27% da variância, por que usar só ele?”**

O escore foi definido antes como a primeira direção principal, e H1 é rejeitada justamente quanto à unidimensionalidade. Os outros componentes não têm sinal teórico e combiná-los exige um critério de ponderação que o método não dá; se esse critério usar o desfecho, a análise vira H4. Somar ou subtrair o segundo componente reduz a AUC de 0,763 para 0,707 ou 0,661 (§6.1 e §6.8).

**“A comparação entre PCA e PLS é justa, se os métodos têm objetivos diferentes?”**

É por isso que ela é informativa. Com os mesmos oito indicadores, a mesma amostra e a mesma avaliação, a diferença entre os dois mede quanto vale, na ponderação, a informação do desfecho (§3.4 e §6.6).

## 3. Desenho e inferência

**“O PCA usa informação do teste?”**

Não. Médias, desvios, correlações e autovetor são estimados só nas firmas de treino, assim como a winsorização do modelo de Brito e Assaf Neto e o número de componentes do PLS, este por validação cruzada aninhada (§4.4).

**“Firma-anos repetidos não violam a independência do DeLong?”**

Violam, e por isso a inferência principal é o bootstrap agrupado por firma, com 2.000 reamostragens e predições fixas, e Bonferroni nas seis comparações de cada horizonte. O DeLong fica só como referência (§4.4 e Tabela 9).

**“A amostra de dois anos é condicionada a uma informação que não existe no momento da previsão.”**

Por isso ela é tratada como entrada no segundo ano. A entrada em até dois anos entre todas as firmas fora da vulnerabilidade em t confirma o resultado: 0,704 do escore contra 0,798 da cobertura, 0,808 do ROA e 0,817 das árvores, com 271 entradas (§4.3, §6.3 e Tabela 10).

**“E se a recuperação judicial foi divulgada antes das demonstrações de t?”**

Conferi as datas das 20 entradas que envolvem recuperação. Em 4, o documento é anterior à divulgação. Sem essas 4, o escore fica em 0,758 e a cobertura em 0,893; sem as 20, em 0,744 e 0,898 (§4.6, §6.8 e Tabela A.5).

**“O resultado vale fora da validação cruzada, no tempo?”**

Vale em um ano: treinando com desfechos até 2021 e testando de 2022 a 2025, com 40 entradas, o escore fica abaixo da cobertura, do ROA, do PLS e das árvores, com diferenças significativas. No segundo ano, com 34 entradas, nenhuma diferença é significativa (§6.3 e Tabela A.3).

## 4. Dados e definição do evento

**“Por que essa definição de vulnerabilidade, e não falência?”**

Falência é pouco frequente entre companhias abertas: no painel, são 12 falências ou liquidações, número insuficiente para uma comparação preditiva. Os três critérios cobrem rotas distintas de deterioração: o patrimônio, o resultado operacional e a via judicial. A ressalva de continuidade do auditor ficou de fora porque exigiria extrair cerca de 6.500 pareceres de um sistema sem interface de dados aberta, o que está explicado no método e nas limitações (§4.3 e §6.9).

**“E as firmas que saíram do painel?”**

Foram mantidas até a última observação. Das 200 saídas, 44 estão associadas a dificuldade financeira. Tratá-las como evento não muda as conclusões, e a limitação é descrita como censura informativa, e não só viés de sobrevivência (§6.8 e Tabela A.5).

**“Vale para outros contextos?”**

A conclusão é para oito indicadores contábeis anuais, companhias abertas brasileiras e esta definição de evento. A própria decomposição mostra que conclusões sobre agregação não devem ser lidas fora da definição de evento que as produziu (§6.9).
