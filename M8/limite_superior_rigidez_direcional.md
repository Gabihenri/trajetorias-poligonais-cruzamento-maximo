# M=8 — limite superior angular e rigidez na igualdade

**Estado atualizado em 13/12/2026.** Este documento registra a cota superior e a rigidez direcional necessária à igualdade. Ele não é, isoladamente, a prova completa do valor do supremo; o fechamento de M8 é dado em conjunto com a família admissível e a prova de não atingibilidade, e também decorre do teorema geral.

## 1. Funcional e distância projetiva

Para oito segmentos, seja
\[
a(P)=\min_{1\le i<j\le8,\ j-i\ge2}|\sin(\theta_i-\theta_j)|.
\]
Use
\[
d_\pi(\theta_i,\theta_j)=\min_{k\in\mathbb Z}|\theta_i-\theta_j-k\pi|\in[0,\pi/2].
\]
Defina \(\alpha=\arcsin(a(P))\). Toda dupla não consecutiva satisfaz \(d_\pi\ge\alpha\).

## 2. Cota superior por paridade

Os quatro segmentos ímpares \(S_1,S_3,S_5,S_7\) são dois a dois não consecutivos. Suas quatro direções distintas no círculo projetivo de comprimento angular \(\pi\) têm quatro gaps cíclicos, cada um com tamanho pelo menos \(\alpha\). Como a soma é \(\pi\), temos \(4\alpha\le\pi\). Portanto
\[
\boxed{A_8\le\sin(\pi/4)=\frac{\sqrt2}{2}.}
\]
O mesmo argumento vale para os quatro segmentos pares.

## 3. Rigidez necessária na igualdade

Se \(a(P)=\sqrt2/2\), então \(\alpha=\pi/4\). Os quatro gaps das direções ímpares precisam ser todos iguais a \(\pi/4\). A mesma conclusão vale para as direções pares. As restrições cruzadas forçam, a menos de rotação e reflexão,
\[
(\theta_1,\ldots,\theta_8)
\equiv(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
\]
Assim, cada classe direcional aparece em um par consecutivo.

Esta rigidez é uma condição necessária; a contradição com a admissibilidade é demonstrada no documento de não atingibilidade.

## 4. Fechamento do caso M=8

A cota inferior é fornecida pela família racional admissível descrita em [construcao_limite_A8_raiz2_sobre_2_nao_atingido.md](construcao_limite_A8_raiz2_sobre_2_nao_atingido.md), cujo funcional tende a \(\sqrt2/2\). A não atingibilidade é provada em [nao_atingibilidade_limite_sqrt2_2.md](nao_atingibilidade_limite_sqrt2_2.md). Em conjunto,
\[
\boxed{A_8=\frac{\sqrt2}{2},\qquad\text{o supremo não é atingido}.}
\]
O resultado também segue do teorema geral, pois \(\lceil8/2\rceil=4\).

A família e o verificador simbólico são evidência reprodutível das condições algébricas codificadas; não substituem a prova analítica nem constituem revisão matemática independente.
