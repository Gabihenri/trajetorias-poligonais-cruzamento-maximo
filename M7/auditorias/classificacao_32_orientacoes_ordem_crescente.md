# M=7 — classificação exata das 32 orientações na ordem crescente

Data: 2026-12-10

## Resultado

Para a ordem de inclinações
\[
t_1<t_2<t_3<t_4<t_5<t_6<t_7,
\]
a enumeração das 32 escolhas de orientação dos cinco segmentos internos foi concluída com certificados racionais exatos:

- **30 orientações excluídas** por certificados duais de Gordan;
- **2 orientações viáveis** por testemunhas racionais que satisfazem as 40 desigualdades estritas de interioridade;
- nas duas testemunhas, os 35 determinantes \(E_{ijk}\) são não nulos.

A classificação vale para esta ordem específica, não para as 2.520 ordens globais.

## Orientações viáveis

A ordem dos bits corresponde a \(i=2,3,4,5,6\), com bit 0 indicando \(\ell=i-1,u=i+1\), e bit 1 indicando \(\ell=i+1,u=i-1\).

As duas orientações viáveis são:
\[
(0,1,0,1,0),\qquad (1,0,1,0,1).
\]

Testemunhas racionais após perturbação:
\[
z^{(a)}=\left(1+\frac1{10000},\frac4{10000},
\frac32+\frac9{10000},\frac{16}{10000},
\frac32+\frac{25}{10000},\frac{36}{10000},
1+\frac{49}{10000}\right),
\]
\[
z^{(b)}=\left(-1+\frac1{10000},\frac4{10000},
-\frac32+\frac9{10000},\frac{16}{10000},
-\frac32+\frac{25}{10000},\frac{36}{10000},
-1+\frac{49}{10000}\right).
\]

A margem mínima entre os lados das desigualdades de interioridade é, respectivamente, \(4999/5000\) e \(1999/2000\). As duas testemunhas têm 35 determinantes não nulos.

## Certificados de impossibilidade

O arquivo `M7/verificadores/verificar_32_orientacoes_ordem_crescente.py` contém os 30 certificados, cada qual com suporte e pesos racionais. Para cada certificado, o script verifica:
\[
\lambda\geq0,\quad \sum_r\lambda_r=1,\quad A^T\lambda=0
\]
com aritmética exata.

## Escopo e interpretação

Pelo teorema de alternativas de Gordan, cada certificado exclui rigorosamente a orientação correspondente. As duas testemunhas demonstram a viabilidade dos sistemas de interioridade e a não degenerescência dos 35 determinantes para essa ordem.

**Não se conclui** que esta seja a única ordem global realizável, nem que existam apenas duas trajetórias ou duas componentes geométricas. O resultado classifica apenas as 32 orientações para a ordem crescente indicada.

## Reprodutibilidade

Verificador: `M7/verificadores/verificar_32_orientacoes_ordem_crescente.py`.

A validação aritmética foi executada no ambiente de análise desta sessão durante a preparação do arquivo. O registro no GitHub não equivale a execução no checkout remoto ou em CI.
