# M8 — criterio escalar exato de viabilidade do bloco S7

## 1. Reducao pela razao

Das condicoes alpha17 e beta47:
[
\operatorname{sgn}(d_1)=\operatorname{sgn}(H_{17}),\quad
\operatorname{sgn}(d_4)=\operatorname{sgn}(K_{47}).
]
Logo, para
[
q=d_4/d_1,\quad \varepsilon=\operatorname{sgn}(H_{17}K_{47}),
]
temos (q=\varepsilon r), com (r>0).

Escreva
[
F=f_1d_1+f_4d_4,\quad G=g_1d_1+g_4d_4,
]
com
[
f_1=Ub-Va,\quad f_4=-UL-Vp,
\quad g_1=-Mb-Na,\quad g_4=ML-Np.
]
As condicoes restantes sao
[
0<f_1+\varepsilon f_4r<K,
\quad
0<g_4+\varepsilon g_1/r<K.
]

## 2. Forma linear em r

Como (r>0), a primeira dupla equivale a
[
f_1+\varepsilon f_4r>0,
\quad
K-f_1-\varepsilon f_4r>0.
]
Multiplicando a segunda dupla por r positivo:
[
g_4r+\varepsilon g_1>0,
\quad
(K-g_4)r-\varepsilon g_1>0.
]
Portanto a viabilidade de S7 equivale exatamente a existir (r>0) tal que as quatro expressoes lineares
[
\boxed{
\begin{aligned}
A_1(r)&=f_1+\varepsilon f_4r>0,\\
A_2(r)&=K-f_1-\varepsilon f_4r>0,\\
A_3(r)&=g_4r+\varepsilon g_1>0,\\
A_4(r)&=(K-g_4)r-\varepsilon g_1>0
\end{aligned}}
]
sejam simultaneamente positivas.

## 3. Criterio de intervalos

Cada desigualdade (c+dr>0) define:
- limite inferior estrito (r>-c/d), se (d>0);
- limite superior estrito (r<-c/d), se (d<0);
- nenhuma restricao adicional, se (d=0,c>0);
- inviabilidade imediata, se (d=0,c\le0).

Inclui-se ainda (r>0). A intersecao e nao vazia se, e somente se, o maior dos limites inferiores for estritamente menor que o menor dos limites superiores, e nenhuma desigualdade constante for inviavel.

Isso fornece um certificado exato em termos de comparacoes entre expressoes racionais nos parametros centrais. Casos de coeficiente nulo precisam ser tratados separadamente, sem divisao por zero.

## 4. Recuperacao de d1,d4

Se um r>0 admissivel existir, escolha (t>0) suficientemente grande e ponha
[
d_1=\operatorname{sgn}(H_{17})t,
\quad d_4=\operatorname{sgn}(K_{47})rt.
]
Tomando (t>|H_{17}|) e (rt>|K_{47}|), as condicoes (0<alpha17,beta47<1) tambem ficam satisfeitas. Portanto o criterio escalar e necessario e suficiente para a viabilidade do bloco S7 isolado, com as variaveis centrais fixadas.

## 5. Limite logico

Este resultado decide somente os quatro cruzamentos associados a S7 com S1 e S4. Ainda nao incorpora os cruzamentos S7 com S2,S3,S5,S6, nem as quatro condicoes de nao concorrencia envolvendo S7,S8. Assim, viabilidade escalar nao prova a existencia de um S7 global admissivel; inviabilidade escalar, contudo, elimina o conjunto central considerado.

