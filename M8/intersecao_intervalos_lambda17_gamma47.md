# M8 — intersecao exata dos intervalos lambda17 e gamma47

## 1. Problema conjunto

Defina
[
\varepsilon=\operatorname{sgn}(H_{17}K_{47}),\quad r=|d_4/d_1|>0.
]
As condicoes sao:
[
0<f_1+\varepsilon f_4r<K,
\qquad
0<g_4-\varepsilon K_{47}/r<K.
]
Ponha (B=\varepsilon f_4) e (c=\varepsilon K_{47}). O sinal de c e o de H17.

## 2. Intervalo de lambda17

Resolver (0<f_1+Br<K), com r>0.

- Se B>0:
[
I_\lambda=(\max(0,-f_1/B),\ (K-f_1)/B),
]
desde que o extremo superior seja maior que o inferior.
- Se B<0:
[
I_\lambda=(\max(0,(K-f_1)/B),\ -f_1/B),
]
desde que o extremo superior seja maior que o inferior.
- Se B=0:
(I_\lambda=(0,\infty)) se e somente se (0<f_1<K); caso contrario, vazio.

Todos os intervalos sao abertos.

## 3. Intervalo de gamma47

A condicao e (0<g_4-c/r<K).

### Caso c>0 (equivale H17>0)
E necessario e suficiente (g_4>0).
- Se (0<g_4\le K):
[
I_\gamma=(c/g_4,\infty).
]
- Se (g_4>K):
[
I_\gamma=(c/g_4,\ c/(g_4-K)).
]

### Caso c<0 (equivale H17<0)
Ponha (c_0=-c>0). E necessario e suficiente (g_4<K).
- Se (g_4\ge0):
[
I_\gamma=(c_0/(K-g_4),\infty).
]
- Se (g_4<0):
[
I_\gamma=(c_0/(K-g_4),\ c_0/(-g_4)).
]

## 4. Criterio conjunto necessario e suficiente

Escreva
[
I_\lambda=(\ell_\lambda,u_\lambda),\quad
I_\gamma=(\ell_\gamma,u_\gamma),
]
permitindo (u=+\infty). O bloco formado pelos cruzamentos (1,7),(4,7), considerados com os denominadores fixados pelos cruzamentos anteriores, e viavel se e somente se:
1. (I_\lambda) nao e vazio;
2. (I_\gamma) nao e vazio;
3.
[
\boxed{\max(\ell_\lambda,\ell_\gamma)
<\min(u_\lambda,u_\gamma).}
]
A estrita desigualdade e essencial: igualdade de extremos nao produz r admissivel.

## 5. Limite logico

Este criterio decide simultaneamente (0<lambda17<1) e (0<gamma47<1), mantendo as variaveis centrais fixas e respeitando as condicoes alpha17,beta47 que fixaram os sinais. Nao inclui os outros cruzamentos de S7 nem as condicoes de nao concorrencia. Assim:
- interseccao vazia elimina o bloco S7 para aqueles dados centrais;
- interseccao nao vazia apenas deixa sobreviver esse subconjunto de condicoes.

## 6. Proximo passo

Substituir (f_1,f_4,g_4,K,H_{17},K_{47}) pelas expressoes centrais e simplificar as comparacoes entre limites em cada combinacao de sinais. Procurar uma desigualdade central que force os intervalos a nao se intersectarem, ou delimite o dominio de sobrevivencia.
