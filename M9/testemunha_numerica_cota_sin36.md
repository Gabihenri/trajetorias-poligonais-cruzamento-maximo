# M9 — testemunha numérica para a cota angular

> **Nota de estado:** este documento registra a etapa exploratória numérica. A construção foi posteriormente substituída pela construção algébrica exata em [demonstracao_A9_sin36_atingido.md](demonstracao_A9_sin36_atingido.md), cujo verificador passou em CI. Os dados abaixo são preservados como histórico, não como fundamento final do teorema.

## Objetivo

Investigar se a cota universal

\[
A_9\leq \sin(36^\circ)
\]

pode ser atingida. Fixamos o ponto interior do simplex angular

\[
(\theta_1,\ldots,\theta_9)
=(0,18,36,54,72,90,108,126,144)^\circ.
\]

A construção abaixo fornece uma testemunha computacional robusta. **Ainda não a classificamos como prova exata**, pois as verificações numéricas de sinais trigonométricos e determinantes precisam ser substituídas por certificados intervalares ou algébricos rigorosos.

## Retas suporte e offsets

Defina

\[
d_i=(\cos\theta_i,\sin\theta_i),\qquad
n_i=(-\sin\theta_i,\cos\theta_i),
\]

e as nove retas

\[
L_i:\ n_i\cdot X=c_i,
\]

com offsets racionais

\[
(c_1,\ldots,c_9)=
\left(
0,-\frac{33778525}{10^8},\frac{21266270}{10^8},
-\frac{15450850}{10^8},\frac{39024692}{10^8},
0,\frac{50655533}{10^8},\frac{6672324}{10^8},
\frac{47552826}{10^8}
\right).
\]

Para \(i=1,\ldots,8\), tome \(P_i=L_i\cap L_{i+1}\).
Escreva um ponto de \(L_i\) como \(c_i n_i+s d_i\). Escolha os extremos livres por

\[
P_0=c_1n_1-d_1,\qquad
P_9=c_9n_9+\frac45d_9.
\]

Assim, cada segmento \(S_i=P_{i-1}P_i\) está na reta suporte \(L_i\).

## Certificados numéricos obtidos

Para a interseção \(L_i\cap L_j\), seu parâmetro na reta \(L_i\) é

\[
s_{ij}=\frac{c_j-c_i\cos(\theta_j-\theta_i)}
{\sin(\theta_i-\theta_j)}.
\]

Com os offsets acima, cálculos em precisão dupla deram:

- Nos sete segmentos internos \(S_2,\ldots,S_8\), todos os parâmetros \(s_{ij}\), para \(|i-j|\geq2\), ficam estritamente entre os parâmetros dos dois vértices adjacentes. A menor folga numérica foi aproximadamente \(0.99999998\).
- Em \(L_1\), o vértice \(P_1\) tem parâmetro aproximadamente \(1.09309603\); os seis cruzamentos requeridos têm parâmetros entre \(-0.80901700\) e \(0.19098301\), contidos no segmento com extremo inicial \(s=-1\).
- Em \(L_9\), o vértice \(P_8\) tem parâmetro aproximadamente \(-1.24760456\); os seis cruzamentos requeridos têm parâmetros entre \(-0.34549151\) e \(0.65450850\), contidos no segmento com extremo final \(s=0.8\).
- Há \(\binom92-8=28\) pares não consecutivos, todos com interseção própria interior segundo esses testes.
- Os 84 determinantes de triplas de retas foram numericamente não nulos. O menor módulo observado foi aproximadamente \(0.02712713\), afastado de zero; portanto os dados numéricos não indicam concorrência tripla.
- As direções têm separação projetiva mínima exatamente \(36^\circ\) pela escolha angular, de modo que o valor funcional da configuração candidata é \(\sin36^\circ\).

## Estado lógico

**Resultado computacional:** os offsets racionais acima parecem realizar uma trajetória admissível de nove segmentos com 28 cruzamentos próprios distintos e funcional \(\sin36^\circ\).

**Não declarado como teorema ainda:** os valores numéricos não substituem prova rigorosa de todas as desigualdades estritas e dos 84 determinantes. A folga observada é positiva e confortável, tornando viável certificar os sinais com aritmética intervalar rigorosa sobre \(\sin(k\pi/10)\) e \(\cos(k\pi/10)\), que são números algébricos.

Se a certificação exata for concluída, combinada com a cota superior universal, resultará

\[
A_9=\sin(36^\circ),
\]

com máximo atingido.

## Próximo passo

Implementar um verificador independente em aritmética racional/algebraica ou intervalar dirigida, cobrindo: (1) os 28 pares e os parâmetros de interioridade; (2) os 84 determinantes de triplas; (3) os nove comprimentos não nulos; (4) as oito condições de não colinearidade consecutiva. Não reduzir o status para teorema antes dessa auditoria.
