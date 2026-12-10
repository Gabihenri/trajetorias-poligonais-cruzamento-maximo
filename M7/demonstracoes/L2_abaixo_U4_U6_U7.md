# Três comparações automáticas adicionais: L2 abaixo de U4, U6 e U7 — M=7

## Hipóteses

\[
0<p<1<q<r<s<v.
\]
Os denominadores das diferenças \(U_j-L_2\) são positivos:
\[
D_{24}=(r-q)(s-q)>0,\quad
D_{26}=(q-1)(r-q)>0,\quad
D_{27}=(r-q)(s-r)>0.
\]

As condições constantes relevantes das cadeias são:
\[
C3:345:\quad h(r-1)-a(q-1)>0,
\]
\[
C4:456:\quad a(q-s)+b(r-q)+h(s-r)>0.
\]

## 1. Prova de L2 < U6

A diferença é
\[
U_6-L_2=\frac{N_{26}}{D_{26}},
\]
com
\[
N_{26}=(q-v)(aq-a-hr+h).
\]
Observe que
\[
aq-a-hr+h
=-[h(r-1)-a(q-1)]<0
\]
por C3:345. Como \(q-v<0\), temos \(N_{26}>0\), e portanto
\[
\boxed{L_2<U_6}.
\]

## 2. Prova de L2 < U4

Defina o termo de C4:456:
\[
W=a(q-s)+b(r-q)+h(s-r).
\]
A condição da cadeia exige \(W>0\). A diferença tem numerador
\[
N_{24}=-(q-v)W.
\]
Como \(q-v<0\) e \(W>0\), resulta \(N_{24}>0\), logo
\[
\boxed{L_2<U_4}.
\]

## 3. Prova de L2 < U7

Com o mesmo \(W>0\), temos
\[
N_{27}=-(r-v)W.
\]
Como \(r-v<0\), segue \(N_{27}>0\), e portanto
\[
\boxed{L_2<U_7}.
\]

## Consequência

Das sete comparações de L2 com os limites superiores das cadeias, três são redundantes diante das condições constantes:
\[
\boxed{L_2<U_4,\quad L_2<U_6,\quad L_2<U_7.}
\]
Elas não precisam ser tratadas como restrições independentes no sistema semialgébrico.

Isso não elimina, por si só, assinaturas externas: apenas reduz o conjunto de comparações cruzadas que precisam ser efetivamente analisadas. As outras quatro comparações \(L_2<U_1,U_2,U_3,U_5\) permanecem para auditoria.

## Verificador simbólico independente

O script associado reconstrói as três diferenças a partir das definições de \(L_2,U_4,U_6,U_7\), confirma as identidades de numerador e denominador e verifica que os numeradores são múltiplos positivos das condições C3:345 ou C4:456 sob a ordem assumida.
