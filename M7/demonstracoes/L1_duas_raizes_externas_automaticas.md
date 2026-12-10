# Auditoria de L1 contra raízes externas — continuação M=7

## Hipóteses

\[
0<p<1<q<r<s<v,\qquad h>0.
\]
O limite inferior é
\[
L_1=-\frac{v-1}{1-p}.
\]
As raízes consideradas são
\[
T_{147}=\frac{vh}{q},\quad
T_{157}=\frac{av}{r},\quad
T_{247}=1+\frac{(v-p)(h-1)}{q-p},
\]
\[
T_{257}=1+\frac{(v-p)(a-1)}{r-p},\quad
T_{357}=\frac{(v-1)a}{r-1}.
\]

## Duas comparações resolvidas automaticamente

A fatoração exata fornece
\[
L_1-T_{147}
=-\frac{hv(p-1)-q(v-1)}{q(p-1)}<0.
\]
De fato, o numerador interno é estritamente negativo e o denominador também é negativo; o sinal externo é negativo. Logo
\[
\boxed{L_1<T_{147}}.
\]

Também
\[
L_1-T_{247}
=-\frac{(p-v)[h(p-1)-(q-1)]}{(p-1)(p-q)}<0.
\]
Aqui \(p-v<0\), \(h(p-1)-(q-1)<0\), e o denominador é positivo. Portanto
\[
\boxed{L_1<T_{247}}.
\]

Consequência: a condição de cadeia \(c>L_1\), por si só, não força os sinais de \(E_{147}\) nem \(E_{247}\).

## Comparações ainda não determinadas

As outras três diferenças são
\[
L_1-T_{157}
=-\frac{av(p-1)-r(v-1)}{r(p-1)},
\]
\[
L_1-T_{257}
=-\frac{(p-v)[a(p-1)-(r-1)]}{(p-1)(p-r)},
\]
\[
L_1-T_{357}
=-\frac{(v-1)[a(p-1)-(r-1)]}{(p-1)(r-1)}.
\]

Como os fatores externos e denominadores têm sinais conhecidos, os sinais de \(L_1-T_{257}\) e \(L_1-T_{357}\) coincidem com o sinal de
\[
K=a(p-1)-(r-1).
\]
O sinal de \(L_1-T_{157}\) coincide com o sinal de
\[
N=av(p-1)-r(v-1).
\]
As condições de cadeia já isoladas nesta etapa fornecem limites superiores para \(a\), mas não foi estabelecido aqui um limite inferior que determine os sinais de \(K\) ou \(N\). Portanto, não se elimina assinatura com essas comparações sem uma nova implicação demonstrada.

## Status da redução

- Resolvidas: \(L_1<T_{147}\) e \(L_1<T_{247}\), automaticamente.
- Em aberto: comparações com \(T_{157},T_{257},T_{357}\).
- Nenhuma nova assinatura eliminada nesta rodada.
- O teto combinatório de assinaturas sobreviventes permanece **138**; esse teto não representa número de componentes conexas ou de configurações geometricamente realizáveis.
