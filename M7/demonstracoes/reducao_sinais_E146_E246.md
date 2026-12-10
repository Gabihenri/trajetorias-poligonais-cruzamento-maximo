# M=7 — redução global dos sinais externos E135, E136, E146 e E246

## Objetivo

Derivar implicações necessárias entre quatro dos dez sinais externos, usando apenas as hipóteses da normalização
\[
0<p<1<q<r<s<v,
\]
e as condições constantes das cadeias orientadas. O resultado reduz o teto combinatório de 1.024 para 512 assinaturas externas possíveis.

## Hipóteses já necessárias

Das condições constantes das cadeias:
\[
h>0,\qquad q-hp>0.
\]
Como \(q>1\), \(s>q\), \(q-p>0\) e \(q>0\), todos os denominadores abaixo são positivos.

Os determinantes externos relevantes são
\[
E_{135}=-a,\qquad E_{136}=-b,
\]
\[
E_{146}=hs-qb,
\]
\[
E_{246}=h(s-p)-b(q-p)-(s-q).
\]
Todos têm sinal estrito, pois a degeneração por três pontos colineares é proibida.

## Lema 1 — implicação entre E246 e E146

Defina os limiares
\[
T_{146}=\frac{hs}{q},\qquad
T_{246}=\frac{h(s-p)-(s-q)}{q-p}.
\]
Então
\[
E_{146}=q(T_{146}-b),\qquad
E_{246}=(q-p)(T_{246}-b).
\]
Além disso,
\[
\begin{aligned}
T_{146}-T_{246}
&=\frac{hs}{q}
-\frac{h(s-p)-(s-q)}{q-p}\\
&=\frac{(s-q)(q-hp)}{q(q-p)}>0.
\end{aligned}
\]
Logo \(T_{246}<T_{146}\). Se \(E_{246}>0\), então \(b<T_{246}<T_{146}\), portanto
\[
\boxed{E_{246}>0\Longrightarrow E_{146}>0.}
\]
Assim, a combinação \((E_{146}<0,E_{246}>0)\) é impossível.

## Lema 2 — setor E136 positivo

Como \(E_{136}=-b\), a hipótese \(E_{136}>0\) equivale a \(b<0\). Das condições constantes já necessárias:
\[
C_1:134=h>0,\qquad C_2:124=q-hp>0,
\]
e da expressão de \(E_{146}\), obtemos
\[
E_{146}=hs-qb>0,
\]
pois \(h,s,q>0\) e \(b<0\).

Também foi estabelecido pela condição \(C_3:356\),
\[
b(r-1)-a(s-1)>0.
\]
Como \(r-1,s-1>0\), se \(a>0\) e \(b<0\), o lado esquerdo seria negativo. Portanto \(a<0\), isto é,
\[
E_{135}=-a>0.
\]
Concluímos:
\[
\boxed{E_{136}>0\Longrightarrow
E_{135}>0\text{ e }E_{146}>0.}
\]

## Contagem das assinaturas externas que sobrevivem às duas implicações

Considere os quatro sinais ordenados
\[
(\operatorname{sgn}E_{135},
\operatorname{sgn}E_{136},
\operatorname{sgn}E_{146},
\operatorname{sgn}E_{246}).
\]

- Se \(E_{136}>0\), os lemas forçam \(E_{135}>0\) e \(E_{146}>0\); o sinal de \(E_{246}\) pode ser qualquer um. Há 2 padrões.
- Se \(E_{136}<0\), o sinal de \(E_{135}\) é livre. Para o par \((E_{146},E_{246})\), são permitidos \((+,+),(+,-),(-,-)\), totalizando 3 padrões; há 2 escolhas para \(E_{135}\). Há 6 padrões.

Portanto, no máximo \(2+6=8\) dos \(2^4=16\) padrões desses quatro sinais podem ocorrer. Os outros seis sinais externos ainda podem assumir, no máximo, \(2^6=64\) combinações. Assim,
\[
\boxed{N_{\mathrm{assinaturas\ externas}}\le 8\cdot64=512.}
\]

## Escopo lógico

Este é um limite superior necessário para a enumeração dos 1.024 vetores de sinais externos usados pelo gerador estrutural. Não afirma que as 512 assinaturas restantes sejam viáveis; elas ainda precisam satisfazer as demais condições constantes, as comparações entre limites em \(c\), e as condições geométricas de interioridade dos segmentos finitos.

A redução não classifica componentes conexas e não substitui a análise das 2.520 ordens estritas possíveis das inclinações na normalização global.

## Verificação simbólica

As identidades algébricas centrais foram verificadas simbolicamente:
\[
E_{146}-q(T_{146}-b)=0,
\qquad
E_{246}-(q-p)(T_{246}-b)=0,
\]
\[
T_{146}-T_{246}
-\frac{(s-q)(q-hp)}{q(q-p)}=0.
\]
A positividade decorre estritamente das hipóteses de ordem e de \(q-hp>0\).
