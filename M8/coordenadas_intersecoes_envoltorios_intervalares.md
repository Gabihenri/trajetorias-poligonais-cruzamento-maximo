# M8 — coordenadas das seis intersecoes e envoltorios intervalares

## 1. Normalizacao afim das quatro retas

No estrato completo (I_+=\{1,\ldots,8\}), as quatro retas-suporte tem direcoes distintas. Por uma transformacao afim que preserva incidencias e paralelismo, podemos escrever:
[
L_H:y=0,\quad L_Q:y=x-p,\quad
L_K:x=r,\quad L_R:y=-x+s.
]
Aqui (p,r,s\in\mathbb R). As quatro direcoes continuam sendo horizontal, inclinacao (+1), vertical e inclinacao (-1).

As seis intersecoes sao:
[
P_2^*=L_H\cap L_Q=(p,0),
]
[
P_4^*=L_Q\cap L_K=(r,r-p),
quad
P_6^*=L_K\cap L_R=(r,s-r),
]
[
X_{HK}=L_H\cap L_K=(r,0),
quad X_{HR}=L_H\cap L_R=(s,0),
]
[
X_{QR}=L_Q\cap L_R=
\left(\frac{p+s}{2},\frac{s-p}{2}\right).
]

A normalizacao e valida desde que as quatro retas tenham as direcoes-limite distintas especificadas. Nao se exige que as seis intersecoes sejam distintas; coincidencias especiais devem ser mantidas como casos separados.

## 2. Pontos obrigatorios nos quatro pares de intervalos

Seja (J_i) o intervalo fechado do segmento (S_i^*) na sua reta-suporte, usando coordenada (x) em (L_H,L_Q,L_R) e coordenada (y) em (L_K).

As incidencias dos 21 pares implicam:
[
\{p,r,s\}\subseteq x(J_1)\cap x(J_2),
]
[
\left\{p,r,\frac{p+s}{2}\right\}
\subseteq x(J_3)\cap x(J_4),
]
[
\{r-p,0,s-r\}
\subseteq y(J_5)\cap y(J_6),
]
[
\left\{r,s,\frac{p+s}{2}\right\}
\subseteq x(J_7)\cap x(J_8).
]

Portanto, cada par de segmentos consecutivos paralelos tem intervalos-limite que contem o envoltorio convexo unidimensional do conjunto de tres coordenadas correspondente.

## 3. Consequencias em termos de extremos

Por exemplo:
[
\min(p,r,s)\le \inf J_1,\inf J_2,
quad
\sup J_1,\sup J_2\le\max(p,r,s)
]
nao e a orientacao correta da inclusao; a condicao correta e:
[
\inf J_1,\inf J_2\le\min(p,r,s),
\qquad
\sup J_1,\sup J_2\ge\max(p,r,s).
]
Analogamente, cada um dos outros seis intervalos precisa conter o minimo e o maximo do seu conjunto de tres coordenadas.

Em particular, se (p,r,s) sao distintos, ambos (J_1,J_2) tem comprimento pelo menos:
[
\max(p,r,s)-\min(p,r,s)>0.
]
Se duas ou tres coordenadas coincidem, essa estimativa pode ser zero e o caso deve ser analisado separadamente.

## 4. O que ainda nao se obtem

Essas condicoes nao determinam a ordem dos vertices (P_0^*,\ldots,P_8^*) dentro das retas, pois os intervalos podem conter-se parcialmente ou sobrepor-se. Tambem nao contradizem a admissibilidade da sequencia: a sobreposicao e uma propriedade do limite.

Nao se deve afirmar que os segmentos-limite de cada par precisam ser identicos. O que foi provado e que ambos contem o mesmo conjunto de tres pontos de intersecao.

## 5. Proximo passo

Combinar os extremos dos intervalos com a estrutura de cadeia:
[
S_1^*\text{ termina em }P_1^*,\quad
S_2^*\text{ parte de }P_1^*,\quad\ldots
]
e as coordenadas dos vertices comuns. Isso produz desigualdades de ordem para os quatro pares de intervalos. A seguir, estudar os casos (p,r,s) distintos, com exatamente duas coordenadas iguais e com as tres iguais. A perturbacao de primeira ordem so deve ser abordada depois dessa classificacao de ordem.
