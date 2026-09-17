# DECRETO N°36.330, de 05 de dezembro de 2024. 

**ALTERA O DECRETO N°35.087, DE 30 DE DEZEMBRO DE 2022, QUE ALTERA O DECRETO N°33.412, DE 20 DE DEZEMBRO DE 2019, E DÁ OUTRAS PROVIDÊNCIAS.**

O GOVERNADOR DO ESTADO DO CEARÁ, no uso das atribuições que lhe conferem os incisos IV e VI do art. 88 da Constituição Estadual, CONSIDERANDO a necessidade de aperfeiçoar e adequar a metodologia para cálculo do Índice Municipal de Qualidade Alfabetização - IQA, que por sua vez incide na metodologia de cálculo do Índice Municipal de Qualidade Educacional - IQE, à política educacional definida pela Secretaria da Educação do Estado do Ceará - Seduc, bem como ao disposto no art. 158, da Constituição Federal, na Lei nº 15.922, de 15 de dezembro de 2015 e na Lei nº 17.320, de 22 de outubro de 2020, 

DECRETA:

**Art. 1º** O Anexo Único do Decreto nº 35.087, de 30 de dezembro de 2022, passa a vigorar com a redação constante do Anexo Único deste Decreto. 

**Art. 2º** Este Decreto entra em vigor na data de sua publicação.

PALÁCIO DA ABOLIÇÃO DO GOVERNO DO ESTADO DO CEARÁ, em Fortaleza, 05 de dezembro de 2024.

**Elmano de Freitas da Costa**
GOVERNADOR DO ESTADO DO CEARÁ

---

## ANEXO ÚNICO DO DECRETO N°36.330, DE 05 DE DEZEMBRO DE 2024
**METODOLOGIA PARA CÁLCULO DO ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - IQE**

**1. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL (IQE)**
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, o IQE é dado pela seguinte expressão:

$$
IQE_{iT} = 0,95 [IQE\_D_{iT}] + 0,05 [IQE\_S_{iT}]
$$

Onde:
*   $IQE_{iT}$ é o Índice Municipal de Qualidade Educacional do Município $i$, no ano $T$ de cálculo;
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Desempenho do Município $i$, no ano $T$ de cálculo; e 
*   $IQE\_S_{iT}$ é o Índice Municipal de Qualidade Educacional – Componente Socioeconômico do Município $i$, no ano $T$ de cálculo.

O ano $T$ de cálculo representa o ano em que os indicadores acima, que compõem o IQE, são calculados. 

**2. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - COMPONENTE DESEMPENHO (IQE_D)** 
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, o IQE_D é dado pela seguinte expressão:

$$
IQE\_D_{iT} = 0,40 [IQA_{iT}] + 0,30 [IQF\_5_{iT}] + 0,25 [IQF\_9_{iT}] + 0,05 \left[ \frac{Apr_{iT}}{\sum_i Apr_{iT}} \right]
$$

Onde:
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Desempenho do Município $i$, no ano $T$ de cálculo;
*   $IQA_{iT}$ é o Índice de Qualidade da Alfabetização do Município $i$, no ano $T$ de cálculo;
*   $IQF\_5_{iT}$ é o Índice de Qualidade da Quinta Série do Ensino Fundamental do Município $i$, no ano $T$ de cálculo; 
*   $IQF\_9_{iT}$ é o Índice de Qualidade da Nona Série do Ensino Fundamental do Município $i$, no ano $T$ de cálculo;
*   $Apr_{iT}$ é a Média da Taxa de Aprovação nas Nove Séries do Ensino Fundamental do Município $i$, no ano $T$ de cálculo;

O ano $T$ de cálculo representa o ano em que os indicadores acima são calculados. 

**2.1. Índice de Qualidade da Alfabetização (IQA)**
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, o IQA é dado pela seguinte expressão:

$$
IQA_{iT} = 0,75 [IQALP_{iT}] + 0,25 [IQAMT_{iT}]
$$

Onde:
*   $IQALP_{iT}$ é o Índice de Qualidade da Alfabetização em “Língua Portuguesa” na segunda série do ensino fundamental do município $i$, no ano $T$ de cálculo; 
*   $IQAMT_{iT}$ é o Índice de Qualidade da Alfabetização em “Matemática" na segunda série do ensino fundamental do município $i$, no ano $T$ de cálculo. 

Para acomodar o processo de transição para a nova forma de cálculo do IQA, os resultados a serem considerados para o cálculo do IQE, entre os anos de 2025 e 2028, devem combinar o resultado do IQA antigo, fixado no ano de cálculo 2024, com os resultados do novo IQA, considerando os pesos definidos no quadro abaixo para cada ano $T$ de cálculo:

| ANO T DE CÁLCULO | IQA 2024 (IQA ANTIGO) | IQA NOVO |
| :---: | :---: | :---: |
| 2025 | 75% | 25% |
| 2026 | 50% | 50% |
| 2027 | 25% | 75% |
| 2028 | 0% | 100% |

**2.2.1. Índice de Qualidade da Alfabetização em Língua Portuguesa na 2ª Série**
O Índice de Qualidade da Alfabetização em "Língua Portuguesa" na segunda série do ensino fundamental é dado pela expressão:

$$
IQALP_{iT} = 0,50 \left[ \frac{APLP\_A_{it}}{\sum_i APLP\_A_{it}} \right] + 0,50 \left[ \frac{\Delta APLP\_A_{it}^N}{\sum_i \Delta APLP\_A_{it}^N} \right]
$$

Em que:
*   $APLP\_A_{it}$ é o resultado padronizado da avaliação em “Língua Portuguesa" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação; 
*   $\Delta APLP\_A_{it}^N$ a variação padronizada do resultado padronizado da avaliação em "Língua Portuguesa" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQALP_{iT}$. Assim, $t$ é definido como: $t=T-1$.

O resultado padronizado da avaliação em "Língua Portuguesa" na segunda série do ensino fundamental é dado pela seguinte expressão:

$$
APLP\_A_{it} = \frac{ALP\_A_{it} - ALP\_A_{mint}}{ALP\_A_{maxt} - ALP\_A_{mint}}
$$

Onde:
*   $ALP\_A_{it}$ é o resultado da avaliação em “Língua Portuguesa" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência da avaliação;
*   $ALP\_A_{mint}$ é o menor $ALP\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;
*   $ALP\_A_{maxt}$ é o maior $ALP\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;

O resultado da avaliação em "Língua Portuguesa" na segunda série do ensino fundamental é dado pela seguinte expressão:

$$
ALP\_A_{it} = [ALPF\_A_{it}] \cdot \left[ \frac{NALP\_A_{it}}{NM\_A_{it}} \right] \cdot [AJFLP\_A_{it}]
$$

Onde:
*   $ALPF\_A_{it}$ é a média dos resultados da proficiência em "Língua Portuguesa" dos alunos da segunda série do ensino fundamental da rede municipal do município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $NALP\_A_{it}$ é o número de alunos da segunda série do ensino fundamental da rede municipal do município $i$ avaliados no exame de Língua Portuguesa do SPAECE-Alfa no ano $t$ de ocorrência da avaliação;
*   $NM\_A_{it}$ é o número de alunos matriculados na segunda série do ensino fundamental da rede municipal do município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $AJFLP\_A_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Língua Portuguesa na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE-Alfa, sendo obtido pela seguinte fórmula:

$$
AJFLP\_A_{it} = [1 - proflpA_{1it}]^2 \cdot [1 - proflpA_{2it}] \cdot [1 + proflpA_{3it}] \cdot [1 + proflpA_{4it}]^2
$$

Em que:
*   $proflpA_{1it}$ é o percentual de alunos classificados com padrão de desempenho "abaixo do básico" de acordo com a avaliação do SPAECE-Alfa para o exame em Língua Portuguesa na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 
*   $proflpA_{2it}$ é o percentual de alunos classificados com padrão de desempenho “básico" de acordo com a avaliação do SPAECE-Alfa para o exame em Língua Portuguesa na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação;
*   $proflpA_{3it}$ é o percentual de alunos classificados com padrão de desempenho “proficiente” de acordo com a avaliação do SPAECE-Alfa para o exame em Língua Portuguesa na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 
*   $proflpA_{4it}$ é o percentual de alunos classificados com padrão de desempenho “avançado” de acordo com a avaliação do SPAECE-Alfa para o exame em Língua Portuguesa na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 

A variação padronizada do resultado padronizado da avaliação em “Língua Portuguesa" na segunda série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_A_{it}^N = \frac{\Delta APLP\_A_{it} - \Delta APLP\_A_{mint}}{\Delta APLP\_A_{maxt} - \Delta APLP\_A_{mint}}
$$

Onde:
*   $\Delta APLP\_A_{it}$ é a variação do resultado padronizado da avaliação em "Língua Portuguesa" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APLP\_A_{mint}$ é a menor $\Delta APLP\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APLP\_A_{maxt}$ é a maior $\Delta APLP\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Língua Portuguesa" na segunda série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APLP\_A_{it} = APLP\_A_{it} - APLP\_A_{it-1}
$$

**2.2.2. Índice de Qualidade Alfabetização em Matemática na 2ª Série**
O Índice de Qualidade da Alfabetização em "Matemática" na segunda série do ensino fundamental é dado pela expressão:

$$
IQAMT_{iT} = 0,50 \left[ \frac{APMT\_A_{it}}{\sum_i APMT\_A_{it}} \right] + 0,50 \left[ \frac{\Delta APMT\_A_{it}^N}{\sum_i \Delta APMT\_A_{it}^N} \right]
$$

Em que:
*   $APMT\_A_{it}$ é o resultado padronizado da avaliação em “Matemática” na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação; 
*   $\Delta APMT\_A_{it}^N$ é a variação padronizada do resultado padronizado da avaliação em "Matemática" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo do $IQAMT_{iT}$. Assim, $t$ é definido como: $t=T-1$.

O resultado padronizado da avaliação em "Matemática" na segunda série do ensino fundamental é dado pela seguinte expressão:

$$
APMT\_A_{it} = \frac{AMT\_A_{it} - AMT\_A_{mint}}{AMT\_A_{maxt} - AMT\_A_{mint}}
$$

Onde:
*   $AMT\_A_{it}$ é o resultado da avaliação em “Matemática" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência da avaliação; 
*   $AMT\_A_{mint}$ é o menor $AMT\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação; 
*   $AMT\_A_{maxt}$ é o maior $AMT\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação; 

O resultado da avaliação em "Matemática" na segunda série do ensino fundamental é dado pela seguinte expressão:

$$
AMT\_A_{it} = [AMTF\_A_{it}] \cdot \left[ \frac{NAMT\_A_{it}}{NM\_A_{it}} \right] \cdot [AJFMT\_A_{it}]
$$

Onde:
*   $AMTF\_A_{it}$ é a média dos resultados da proficiência em "Matemática" dos alunos da segunda série do ensino fundamental da rede municipal do município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa; 
*   $NAMT\_A_{it}$ é o número de alunos da segunda série do ensino fundamental da rede municipal do município $i$ avaliados no exame de Matemática do SPAECE-Alfa no ano $t$ de ocorrência da avaliação;
*   $NM\_A_{it}$ é o número de alunos matriculados na segunda série do ensino fundamental da rede municipal do município $i$, no ano $t$ de ocorrência da avaliação do SPAECE-Alfa;
*   $AJFMT\_A_{it}$ é um fator de ajuste que representa a universalização do aprendizado em Matemática na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação. Esse fator de ajuste é calculado a partir de dados da avaliação do SPAECE-Alfa, sendo obtido pela seguinte fórmula:

$$
AJFMT\_A_{it} = [1 - profmtA_{1it}]^2 \cdot [1 - profmtA_{2it}] \cdot [1 + profmtA_{3it}] \cdot [1 + profmtA_{4it}]^2
$$

Em que:
*   $profmtA_{1it}$ é o percentual de alunos classificados com padrão de desempenho “abaixo do básico" de acordo com a avaliação do SPAECE-Alfa para o exame em Matemática na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação;
*   $profmtA_{2it}$ é o percentual de alunos classificados com padrão de desempenho "básico" de acordo com a avaliação do SPAECE-Alfa para o exame em Matemática na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 
*   $profmtA_{3it}$ é o percentual de alunos classificados com padrão de desempenho "proficiente" de acordo com a avaliação do SPAECE-Alfa para o exame em Matemática na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 
*   $profmtA_{4it}$ é o percentual de alunos classificados com padrão de desempenho "avançado" de acordo com a avaliação do SPAECE-Alfa para o exame em Matemática na segunda série do ensino fundamental da rede municipal no município $i$, no ano $t$ de ocorrência da avaliação; 

A variação padronizada do resultado padronizado da avaliação em "Matemática" na segunda série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_A_{it}^N = \frac{\Delta APMT\_A_{it} - \Delta APMT\_A_{mint}}{\Delta APMT\_A_{maxt} - \Delta APMT\_A_{mint}}
$$

Onde:
*   $\Delta APMT\_A_{it}$ é a variação do resultado padronizado da avaliação em “Matemática" na segunda série do ensino fundamental do município $i$, no ano $t$ de ocorrência de avaliação, em relação ao ano $(t-1)$ de ocorrência da avaliação anterior;
*   $\Delta APMT\_A_{mint}$ é a menor $\Delta APMT\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;
*   $\Delta APMT\_A_{maxt}$ é a maior $\Delta APMT\_A_{it}$ entre todos os municípios cearenses no ano $t$ de ocorrência da avaliação;

A variação do resultado padronizado da avaliação em "Matemática" na segunda série do ensino fundamental é dada pela seguinte expressão:

$$
\Delta APMT\_A_{it} = APMT\_A_{it} - APMT\_A_{it-1}
$$

**2.2. Índice de Qualidade da Quinta Série do Ensino Fundamental (IQF_5)**
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, o IQF_5 é dado pela seguinte expressão:

$$
IQF\_5_{iT} = 0,50 [IQLP\_5_{iT}] + 0,50 [IQMT\_5_{iT}]
$$

Onde:
*   $IQLP\_5_{iT}$ é o Índice de Qualidade Educacional em "Língua Portuguesa" na quinta série do ensino fundamental do município $i$, no ano $T$ de cálculo; 
*   $IQMT\_5_{iT}$ é o Índice de Qualidade Educacional em "Matemática" na quinta série do ensino fundamental do município $i$, no ano $T$ de cálculo. 

*(Os cálculos referentes à Língua Portuguesa ($IQLP\_5$) e Matemática ($IQMT\_5$) da 5ª série, assim como os do 9º ano ($IQF\_9$), seguem estrutura algébrica equivalente à 2ª série utilizando as variáveis correspondentes à série, ex: $APLP\_5_{it}$, $ALP\_5_{it}$, etc.)*

**2.4. Média da Taxa de Aprovação nas Nove Séries do Ensino Fundamental (Apr)**
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, a Apr é dada pela seguinte expressão:

$$
Apr_{iT} = \frac{\sum_s NAPRV_{sit}}{\sum_s NM_{sit}}, \text{ onde } s (\text{série}) = 1, 2..., 8, 9.
$$

Em que:
*   $NAPRV_{sit}$ é o número de alunos aprovados na série $s$, no município $i$, no ano $t$ de ocorrência da avaliação;
*   $NM_{sit}$ é o número de alunos matriculados na série $s$, no município $i$, no ano $t$.

O ano $t$ de ocorrência da avaliação representa o ano em que são aplicadas as avaliações que fornecerão os dados para o cálculo da $Apr_{iT}$. Assim, $t$ é definido como: $t=T-1$.

**3. ÍNDICE MUNICIPAL DE QUALIDADE EDUCACIONAL - COMPONENTE SOCIOECONÔMICO (IQE_S)**
Para um determinado município cearense $i$, em um determinado ano $T$ de cálculo, o IQE_S é dado pela seguinte expressão:

$$
IQE\_S_{iT} = \frac{ISE\_A_{iT}}{\sum_i ISE\_A_{iT}}
$$

Onde:
*   $IQE\_S_{iT}$ é o Índice Municipal de Qualidade Educacional - Componente Socioeconômico do Município $i$, no ano $T$ de cálculo;
*   $ISE\_A_{iT}$ é o Índice Socioeconômico Ajustado do Município $i$, no ano $T$ de cálculo;

O Índice Socioeconômico Ajustado é dado pela seguinte expressão:

$$
ISE\_A_{iT} = \frac{IQE\_D_{iT}}{ISE_{it} / \sum_i ISE_{it}}
$$

Em que:
*   $IQE\_D_{iT}$ é o Índice Municipal de Qualidade Educacional – Componente Desempenho do Município $i$, no ano $T$ de cálculo;
*   $ISE_{it}$ é o Indicador Socioeconômico dos Educandos produzido pela Secretaria da Educação do Estado do Ceará (SEDUC) quando da realização do SPAECE, no ano $t$ para o município cearense $i$, considerando a rede de ensino pública municipal.

O ano $T$ de cálculo representa o ano em que os indicadores são calculados. 
O ano $t$ indica o ano de referência do ISE, sendo definido como: $t=T-1$.