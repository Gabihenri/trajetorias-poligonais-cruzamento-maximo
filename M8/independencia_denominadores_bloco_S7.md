# M8 — independencia dos denominadores do bloco S7

## 1. Formas lineares

No ramo (p>0), com (a,b,\lambda,\rho,X>0):
[
D_{17}=\lambda\rho X m+pn,
\qquad D_{47}=bm-an.
]
As duas formas lineares em ((m,n)) tem matriz de coeficientes
[
M_7=\begin{pmatrix}
\lambda\rho X & p\\
b & -a
\end{pmatrix}.
]
Seu determinante e
[
\det M_7=-a\lambda\rho X-pb
=[v_1,v_4]<0.
]
Logo as formas sao linearmente independentes.

## 2. Consequencia para os sinais

A aplicacao linear
[
(m,n)\longmapsto(D_{17},D_{47})
]
e um isomorfismo de (ℝ^2). Portanto, antes de impor as desigualdades de interioridade, cada um dos quatro pares
[
(\operatorname{sgn}D_{17},\operatorname{sgn}D_{47})
\in\{(+,+),(+,-),(-,+),(-,-)\}
]
ocorre em um cone aberto nao vazio do plano ((m,n)).

Assim, nenhum dos quatro pares de sinais pode ser descartado apenas pela relacao entre os denominadores. Qualquer eliminacao precisa usar os numeradores e as condicoes de interioridade.

## 3. Limite do resultado

A independencia linear nao garante que haja um (v_7) que satisfaca simultaneamente os oito requisitos de cruzamento proprio. Ela apenas prova que a particao em quatro pares de sinais e genuina e que todos os cones iniciais sao nao vazios.

## 4. Consequencia computacional

Pode-se trocar as variaveis ((m,n)) por ((D_{17},D_{47})), pois a transformacao e invertivel. Isso pode simplificar a analise de viabilidade do bloco S7, desde que todas as demais formas lineares sejam transformadas pela matriz inversa, sem impor normalizacao de escala.
