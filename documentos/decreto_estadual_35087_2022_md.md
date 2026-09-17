# DECRETO N°35.087, de 30 de dezembro de 2022.

**ALTERA O DECRETO N°33.412, DE 20 DE DEZEMBRO DE 2019, E DÁ OUTRAS PROVIDÊNCIAS.**

A GOVERNADORA DO ESTADO DO CEARÁ, no uso das suas atribuições que lhe confere o art. 88, incisos IV e XIX, da Constituição do Estado do Ceará, e CONSIDERANDO a necessidade de aperfeiçoar e adequar a metodologia para cálculo do Índice Municipal de Qualidade Educacional - IQE, à política educacional definida pela Secretaria da Educação do Estado do Ceará - SEDUC, bem como, os dispostos previstos na Constituição Federal em seu art. 158, alterado pela EC 108, de 26 de agosto de 2020, Lei Estadual nº 15.922, de 15 de dezembro de 2015 e na Lei Estadual nº 17.320, de 23 de outubro de 2020, publicada em 24 de maio de 2021, 

DECRETA:

**Art. 1º** O Índice Municipal de Qualidade Educacional de cada Município é calculado considerando indicadores para o 2º, o 5º e o 9º anos do ensino fundamental da rede municipal que, previstos em Decreto do Poder Executivo, revelem a melhoria nos resultados de aprendizagem e de aumento da equidade, considerado o nível socioeconômico dos educandos.

**Art. 2º** O Anexo Único do Decreto Estadual nº 33.412, de 20 de dezembro de 2019, passa a vigorar com a redação constante do Anexo Único deste Decreto.

**Art. 3º** Este Decreto entra em vigor na data de sua publicação.

**Art. 4º** Revogam-se as disposições em contrário.

PALÁCIO DA ABOLIÇÃO, DO GOVERNO DO ESTADO DO CEARÁ, em Fortaleza aos 30 de dezembro de 2022.

**Maria Izolda Cela de Arruda Coelho**
GOVERNADORA DO ESTADO DO CEARÁ

---

## ANEXO ÚNICO DO DECRETO N°35.087, DE 30 DE DEZEMBRO DE 2022
**METODOLOGIA PARA CÁLCULO DO ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - IQE**

**1. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL (IQE)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQE é dado pela seguinte expressão:

$$
IQE_{iT} = 0,95 [IQE\_D_{iT}] + 0,05 [IQE\_S_{iT}]
$$

Onde:
*   $IQE_{iT}$ é o Índice Municipal de Qualidade Educacional do Município $i$, no ano $T$ de cálculo;
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Desempenho do Município $i$, no ano $T$ de cálculo; e
*   $IQE\_S_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Socioeconômico do Município $i$, no ano $T$ de cálculo.

O ano $T$ de cálculo representa o ano em que os indicadores acima, que compõem o IQE, são calculados.

**2. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - COMPONENTE DESEMPENHO (IQE_D)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQE_D é dado pela seguinte expressão:

$$
IQE\_D_{iT} = 0,40[IQA_{iT}] + 0,30[IQF\_5_{iT}] + 0,25[IQF\_9_{iT}] + 0,05 \left[ \frac{Apr_{iT}}{\sum_i Apr_{iT}} \right]
$$

Onde:
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Desempenho do Município $i$, no ano $T$ de cálculo; 
*   $IQA_{iT}$ é o Índice de Qualidade da Alfabetização do Município $i$, no ano $T$ de cálculo;
*   $IQF\_5_{iT}$ é o Índice de Qualidade da Quinta Série do Ensino Fundamental do Município $i$, no ano $T$ de cálculo;
*   $IQF\_9_{iT}$ é o Índice de Qualidade da Nona Série do Ensino Fundamental do Município $i$, no ano $T$ de cálculo;
*   $Apr_{iT}$ é a Média da Taxa de Aprovação nas Nove Séries do Ensino Fundamental do Município $i$, no ano $T$ de cálculo;

O ano $T$ de cálculo representa o ano em que os indicadores acima são calculados.

**2.1. Índice de Qualidade da Alfabetização (IQA)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQA é dado pela seguinte expressão:

$$
IQA_{iT} = 0,75 \left[ \frac{EA_{it}}{\sum_i EA_{it}} \right] + 0,25 \left[ \frac{\Delta EA_{it}^N}{\sum_i \Delta EA_{it}^N} \right]
$$

Onde:
*   $EA_{it}$ é o resultado padronizado da avaliação da alfabetização do Município $i$, no ano $t$ de ocorrência de avaliação;
*   $\Delta EA_{it}^N$ é a variação padronizada do resultado padronizado da avaliação da alfabetização do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do IQA. Assim, $t$ é definido como: $t=T-1$.

O resultado padronizado da avaliação da alfabetização é dado pela seguinte expressão:

$$
EA_{it} = \frac{AA_{it} - AA_{mint}}{AA_{maxt} - AA_{mint}}
$$

Onde:
*   $AA_{it}$ é o resultado da avaliação da alfabetização do Município $i$, no ano $t$ de ocorrência da avaliação; 
*   $AA_{mint}$ é o menor $AA_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação; 
*   $AA_{maxt}$ é o maior $AA_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação da alfabetização é dado pela seguinte expressão:

$$
AA_{it} = [M\acute{e}dia_{it}] \cdot \left[ \frac{NA_{it}}{NM_{it}} \right] \cdot [AJA_{it}]
$$

Onde:
*   $M\acute{e}dia_{it}$ é a média dos resultados da proficiência dos alunos da segunda série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $NA_{it}$ é o número de alunos da segunda série do ensino fundamental da rede municipal do Município $i$ avaliados no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $NM_{it}$ é o número de alunos matriculados na segunda série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $AJA_{it}$ é um fator de ajuste que representa a universalização do aprendizado na segunda série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE-Alfa, sendo obtido pela seguinte fórmula:

$$
AJA_{it} = [1 - alfa\_1_{it}]^3 \cdot [1 - alfa\_2_{it}]^1 \cdot [1 + alfa\_3_{it}]^2
$$

Onde:
*   $alfa\_1_{it}$ é o percentual de alunos classificados como "não alfabetizados" de acordo com a avaliação do SPAECE-Alfa para a segunda série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $alfa\_2_{it}$ é o percentual de alunos classificados com "alfabetização incompleta" de acordo com a avaliação do SPAECE-Alfa para a segunda série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $alfa\_3_{it}$ é o percentual de alunos classificados com alfabetização "desejável" de acordo com a avaliação do SPAECE-Alfa para a segunda série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação.

A variação padronizada do resultado padronizado da avaliação da alfabetização é dada pela seguinte expressão:

$$
\Delta EA_{it}^N = \frac{\Delta EA_{it} - \Delta EA_{mint}}{\Delta EA_{maxt} - \Delta EA_{mint}}
$$

Onde:
*   $\Delta EA_{it}$ é a variação do resultado padronizado da avaliação da alfabetização do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta EA_{mint}$ é a menor $\Delta EA_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta EA_{maxt}$ é a maior $\Delta EA_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação. 

A variação do resultado padronizado da avaliação da alfabetização é dada pela seguinte expressão:

$$
\Delta EA_{it} = EA_{it} - EA_{it-1}
$$

**2.2. Índice de Qualidade da Quinta Série do Ensino Fundamental (IQF_5)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQF_5 é dado pela seguinte expressão:

$$
IQF\_5_{iT} = 0,50[IQLP\_5_{iT}] + 0,50[IQMT\_5_{iT}]
$$

Onde:
*   $IQLP\_5_{iT}$ é o Índice de Qualidade Educacional em "Língua Portuguesa" na quinta série do ensino fundamental do Município $i$, no ano $T$ de cálculo; 
*   $IQMT\_5_{iT}$ é o Índice de Qualidade Educacional em "Matemática" na quinta série do ensino fundamental do Município $i$, no ano $T$ de cálculo. 

**2.2.1. Índice de Qualidade Educacional em Língua Portuguesa na 5ª Série**
O Índice de Qualidade Educacional em "Língua Portuguesa" na quinta série do ensino fundamental é dado pela expressão:

$$
IQLP\_5_{iT} = 0,50 \left[ \frac{APLP\_5_{it}}{\sum_i APLP\_5_{it}} \right] + 0,50 \left[ \frac{\Delta APLP\_5_{it}^N}{\sum_i \Delta APLP\_5_{it}^N} \right]
$$

Em que:
*   $APLP\_5_{it}$ é o resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação;
*   $\Delta APLP\_5_{it}^N$ é a variação padronizada do resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQLP\_5_{iT}$. Assim, $t$ é definido como: $t=T-1$.

O resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental é dado pela seguinte expressão:

$$
APLP\_5_{it} = \frac{ALP\_5_{it} - ALP\_5_{mint}}{ALP\_5_{maxt} - ALP\_5_{mint}}
$$

Onde:
*   $ALP\_5_{it}$ é o resultado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência da avaliação;
*   $ALP\_5_{mint}$ é o menor $ALP\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $ALP\_5_{maxt}$ é o maior $ALP\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental é dado pela seguinte expressão:

$$
ALP\_5_{it} = [ALPF\_5_{it}] \cdot \left[ \frac{NALP\_5_{it}}{NM\_5_{it}} \right] \cdot [AJFLP\_5_{it}]
$$

Onde:
*   $ALPF\_5_{it}$ é a média dos resultados da proficiência em "Língua Portuguesa" dos alunos da quinta série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $NALP\_5_{it}$ é o número de alunos da quinta série do ensino fundamental da rede municipal do Município $i$ avaliados no exame de Língua Portuguesa do SPAECE no ano $t$ de ocorrência da avaliação;
*   $NM\_5_{it}$ é o número de alunos matriculados na quinta série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $AJFLP\_5_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Língua Portuguesa na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE, sendo obtido pela seguinte fórmula:

$$
AJFLP\_5_{it} = [1 - proflp5\_1_{it}]^2 \cdot [1 + proflp5\_2_{it}]^2
$$

Em que:
*   $proflp5\_1_{it}$ é o percentual de alunos classificados com padrão de desempenho "muito crítico" de acordo com a avaliação do SPAECE para o exame em Língua Portuguesa na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $proflp5\_2_{it}$ é o percentual de alunos classificados com padrão de desempenho "adequado" de acordo com a avaliação do SPAECE para o exame em Língua Portuguesa na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação.

A variação padronizada do resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_5_{it}^N = \frac{\Delta APLP\_5_{it} - \Delta APLP\_5_{mint}}{\Delta APLP\_5_{maxt} - \Delta APLP\_5_{mint}}
$$

Onde:
*   $\Delta APLP\_5_{it}$ é a variação do resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APLP\_5_{mint}$ é a menor $\Delta APLP\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APLP\_5_{maxt}$ é a maior $\Delta APLP\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Língua Portuguesa" na quinta série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_5_{it} = APLP\_5_{it} - APLP\_5_{it-1}
$$

**2.2.2. Índice de Qualidade Educacional em Matemática na 5ª Série**
O Índice de Qualidade Educacional em "Matemática" na quinta série do ensino fundamental é dado pela expressão:

$$
IQMT\_5_{iT} = 0,50 \left[ \frac{APMT\_5_{it}}{\sum_i APMT\_5_{it}} \right] + 0,50 \left[ \frac{\Delta APMT\_5_{it}^N}{\sum_i \Delta APMT\_5_{it}^N} \right]
$$

Em que:
*   $APMT\_5_{it}$ é o resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação;
*   $\Delta APMT\_5_{it}^N$ é a variação padronizada do resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQMT\_5_{iT}$. Assim, $t$ é definido como: $t=T-1$.

O resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental é dado pela seguinte expressão:

$$
APMT\_5_{it} = \frac{AMT\_5_{it} - AMT\_5_{mint}}{AMT\_5_{maxt} - AMT\_5_{mint}}
$$

Onde:
*   $AMT\_5_{it}$ é o resultado da avaliação em "Matemática" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência da avaliação;
*   $AMT\_5_{mint}$ é o menor $AMT\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $AMT\_5_{maxt}$ é o maior $AMT\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação em "Matemática" na quinta série do ensino fundamental é dado pela seguinte expressão:

$$
AMT\_5_{it} = [AMTF\_5_{it}] \cdot \left[ \frac{NAMT\_5_{it}}{NM\_5_{it}} \right] \cdot [AJFMT\_5_{it}]
$$

Onde:
*   $AMTF\_5_{it}$ é a média dos resultados da proficiência em "Matemática" dos alunos da quinta série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $NAMT\_5_{it}$ é o número de alunos da quinta série do ensino fundamental da rede municipal do Município $i$ avaliados no exame de Matemática do SPAECE no ano $t$ de ocorrência da avaliação;
*   $NM\_5_{it}$ é o número de alunos matriculados na quinta série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $AJFMT\_5_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Matemática na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE, sendo obtido pela seguinte fórmula:

$$
AJFMT\_5_{it} = [1 - profmt5\_1_{it}]^2 \cdot [1 + profmt5\_2_{it}]^2
$$

Em que:
*   $profmt5\_1_{it}$ é o percentual de alunos classificados com padrão de desempenho "muito crítico" de acordo com a avaliação do SPAECE para o exame em Matemática na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $profmt5\_2_{it}$ é o percentual de alunos classificados com padrão de desempenho "adequado" de acordo com a avaliação do SPAECE para o exame em Matemática na quinta série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação.

A variação padronizada do resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_5_{it}^N = \frac{\Delta APMT\_5_{it} - \Delta APMT\_5_{mint}}{\Delta APMT\_5_{maxt} - \Delta APMT\_5_{mint}}
$$

Onde:
*   $\Delta APMT\_5_{it}$ é a variação do resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APMT\_5_{mint}$ é a menor $\Delta APMT\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APMT\_5_{maxt}$ é a maior $\Delta APMT\_5_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Matemática" na quinta série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_5_{it} = APMT\_5_{it} - APMT\_5_{it-1}
$$

**2.3. Índice de Qualidade da Nona Série do Ensino Fundamental (IQF_9)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQF_9 é dado pela seguinte expressão:

$$
IQF\_9_{iT} = 0,50[IQLP\_9_{iT}] + 0,50[IQMT\_9_{iT}]
$$

Onde:
*   $IQLP\_9_{iT}$ é o Índice de Qualidade Educacional em "Língua Portuguesa" na nona série do ensino fundamental do Município $i$, no ano $T$ de cálculo;
*   $IQMT\_9_{iT}$ é o Índice de Qualidade Educacional em "Matemática" na nona série do ensino fundamental do Município $i$ no ano $T$ de cálculo.

**2.3.1. Índice de Qualidade Educacional em Língua Portuguesa na 9ª Série**
O Índice de Qualidade Educacional em "Língua Portuguesa" na nona série do ensino fundamental é dado pela expressão:

$$
IQLP\_9_{iT} = 0,50 \left[ \frac{APLP\_9_{it}}{\sum_i APLP\_9_{it}} \right] + 0,50 \left[ \frac{\Delta APLP\_9_{it}^N}{\sum_i \Delta APLP\_9_{it}^N} \right]
$$

Em que:
*   $APLP\_9_{it}$ é o resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação;
*   $\Delta APLP\_9_{it}^N$ é a variação padronizada do resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQLP\_9_{iT}$. Assim, $t$ é definido como: $t=T-1$

O resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental é dado pela seguinte expressão:

$$
APLP\_9_{it} = \frac{ALP\_9_{it} - ALP\_9_{mint}}{ALP\_9_{maxt} - ALP\_9_{mint}}
$$

Onde:
*   $ALP\_9_{it}$ é o resultado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência da avaliação;
*   $ALP\_9_{mint}$ é o menor $ALP\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $ALP\_9_{maxt}$ é o maior $ALP\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental é dado pela seguinte expressão:

$$
ALP\_9_{it} = [ALPF\_9_{it}] \cdot \left[ \frac{NALP\_9_{it}}{NM\_9_{it}} \right] \cdot [AJFLP\_9_{it}]
$$

Onde:
*   $ALPF\_9_{it}$ é a média dos resultados da proficiência em "Língua Portuguesa" dos alunos da nona série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $NALP\_9_{it}$ é o número de alunos da nona série do ensino fundamental da rede municipal do Município $i$ avaliados no exame de Língua Portuguesa do SPAECE no ano $t$ de ocorrência da avaliação;
*   $NM\_9_{it}$ é o número de alunos matriculados na nona série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $AJFLP\_9_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Língua Portuguesa na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE, sendo obtido pela seguinte fórmula:

$$
AJFLP\_9_{it} = [1 - proflp9\_1_{it}]^2 \cdot [1 + proflp9\_2_{it}]^2
$$

Em que:
*   $proflp9\_1_{it}$ é o percentual de alunos classificados com padrão de desempenho "muito crítico" de acordo com a avaliação do SPAECE para o exame em Língua Portuguesa na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $proflp9\_2_{it}$ é o percentual de alunos classificados com padrão de desempenho "adequado" de acordo com a avaliação do SPAECE para o exame em Língua Portuguesa na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação.

A variação padronizada do resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_9_{it}^N = \frac{\Delta APLP\_9_{it} - \Delta APLP\_9_{mint}}{\Delta APLP\_9_{maxt} - \Delta APLP\_9_{mint}}
$$

Onde:
*   $\Delta APLP\_9_{it}$ é a variação do resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APLP\_9_{mint}$ é a menor $\Delta APLP\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APLP\_9_{maxt}$ é a maior $\Delta APLP\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Língua Portuguesa" na nona série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_9_{it} = APLP\_9_{it} - APLP\_9_{it-1}
$$

**2.3.2. Índice de Qualidade Educacional em Matemática na 9ª Série**
O Índice de Qualidade Educacional em "Matemática" na nona série do ensino fundamental é dado pela expressão:

$$
IQMT\_9_{iT} = 0,50 \left[ \frac{APMT\_9_{it}}{\sum_i APMT\_9_{it}} \right] + 0,50 \left[ \frac{\Delta APMT\_9_{it}^N}{\sum_i \Delta APMT\_9_{it}^N} \right]
$$

Em que:
*   $APMT\_9_{it}$ é o resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação;
*   $\Delta APMT\_9_{it}^N$ é a variação padronizada do resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQMT\_9_{iT}$. Assim, $t$ é definido como: $t=T-1$

O resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental é dado pela seguinte expressão:

$$
APMT\_9_{it} = \frac{AMT\_9_{it} - AMT\_9_{mint}}{AMT\_9_{maxt} - AMT\_9_{mint}}
$$

Onde:
*   $AMT\_9_{it}$ é o resultado da avaliação em "Matemática" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência da avaliação;
*   $AMT\_9_{mint}$ é o menor $AMT\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $AMT\_9_{maxt}$ é o maior $AMT\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação em "Matemática" na nona série do ensino fundamental é dado pela seguinte expressão:

$$
AMT\_9_{it} = [AMTF\_9_{it}] \cdot \left[ \frac{NAMT\_9_{it}}{NM\_9_{it}} \right] \cdot [AJFMT\_9_{it}]
$$

Onde:
*   $AMTF\_9_{it}$ é a média dos resultados da proficiência em "Matemática" dos alunos da nona série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $NAMT\_9_{it}$ é o número de alunos da nona série do ensino fundamental da rede municipal do Município $i$ avaliados no exame de Matemática do SPAECE no ano $t$ de ocorrência da avaliação;
*   $NM\_9_{it}$ é o número de alunos matriculados na nona série do ensino fundamental da rede municipal do Município $i$, no ano $t$ de ocorrência da avaliação do SPAECE;
*   $AJFMT\_9_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Matemática na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE, sendo obtido pela seguinte fórmula:

$$
AJFMT\_9_{it} = [1 - profmt9\_1_{it}]^2 \cdot [1 + profmt9\_2_{it}]^2
$$

Em que:
*   $profmt9\_1_{it}$ é o percentual de alunos classificados com padrão de desempenho "muito crítico" de acordo com a avaliação do SPAECE para o exame em Matemática na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $profmt9\_2_{it}$ é o percentual de alunos classificados com padrão de desempenho "adequado" de acordo com a avaliação do SPAECE para o exame em Matemática na nona série do ensino fundamental da rede municipal no Município $i$, no ano $t$ de ocorrência da avaliação.

A variação padronizada do resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_9_{it}^N = \frac{\Delta APMT\_9_{it} - \Delta APMT\_9_{mint}}{\Delta APMT\_9_{maxt} - \Delta APMT\_9_{mint}}
$$

Em que:
*   $\Delta APMT\_9_{it}$ é a variação do resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental do Município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APMT\_9_{mint}$ é a menor $\Delta APMT\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APMT\_9_{maxt}$ é a maior $\Delta APMT\_9_{it}$ entre todos os Municípios Cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Matemática" na nona série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_9_{it} = APMT\_9_{it} - APMT\_9_{it-1}
$$

**2.4. Média da Taxa de Aprovação nas Nove Séries do Ensino Fundamental (Apr)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, a Apr é dada pela seguinte expressão:

$$
Apr_{iT} = \frac{\sum_s NAPRV_{sit}}{\sum_s NM_{sit}} \text{, onde } s(\text{série}) = 1, 2..., 8, 9.
$$

Em que:
*   $NAPRV_{sit}$ é o número de alunos aprovados na série $s$, no Município $i$, no ano $t$ de ocorrência da avaliação;
*   $NM_{sit}$ é o número de alunos matriculados na série $s$, no Município $i$, no ano $t$

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo da $Apr_{iT}$. Assim, $t$ é definido como: $t=T-1$

**3. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - COMPONENTE SOCIOECONÔMICO (IQE_S)**
Para um determinado Município Cearense $i$, em um determinado ano $T$ de cálculo, o IQE_S é dado pela seguinte expressão:

$$
IQE\_S_{iT} = \frac{INSE\_A_{iT}}{\sum_i INSE\_A_{iT}}
$$

Onde:
*   $IQE\_S_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Socioeconômico do Município $i$, no ano $T$ de cálculo;
*   $INSE\_A_{iT}$ é o Índice Socioeconômico Ajustado do Município $i$, no ano $T$ de cálculo;

O Índice Socioeconômico Ajustado é dado pela seguinte expressão:

$$
INSE\_A_{iT} = \frac{IQE\_D_{iT}}{\left( \frac{INSE_{iP}}{\sum_i INSE_{iP}} \right)}
$$

Em que:
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Desempenho do Município $i$, no ano $T$ de cálculo;
*   $INSE_{iP}$ é o Indicador de Nível Socioeconômico do SAEB (INSE) calculado pelo Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (INEP) publicado no ano $P$ para o Município Cearense $i$, considerando a rede de ensino pública municipal.

O ano $T$ de cálculo representa o ano em que os indicadores acima são calculados.
O ano $P$ indica o ano da publicação do INSE realizada pelo INEP.

No ano de cálculo 2023 (T=2023), será utilizada a publicação INSE/INEP de 2021 (P=2021). Nos anos seguintes, será utilizada a publicação mais recente disponível até o final do mês de julho do ano T de cálculo. Caso não ocorra novas atualizações até o final do mês de julho do ano T de cálculo, utilizar-se-á o INSE empregado no ano anterior (T-1).