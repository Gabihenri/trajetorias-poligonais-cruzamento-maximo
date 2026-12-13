# M8 — classificacao completa das orientacoes de v7 e v8 pelo cruzamento com S6

## Parametrizacao

Considere
[
v_6=(-A,-B),quad
v_7=\varepsilon_7m(1,-t),quad
v_8=\varepsilon_8r(1,-k),
]
com (A,B,m,t,k,r>0) e (\varepsilon_7,\varepsilon_8\in\{-1,+1\}). O raio de (S_8), visto de (P_7), tem direcao
[
w=\varepsilon_8(1,-k).
]

Os extremos de (S_6), relativos a (P_7), sao
[
x_6=P_5-P_7=(A-\varepsilon_7m,B+\varepsilon_7tm),
]
[
y_6=P_6-P_7=P_6-(P_6+v_7)=-v_7
=(-\varepsilon_7m,\varepsilon_7tm).
]

## Determinantes

Com ([u,v]=u_xv_y-u_yv_x):
[
D=[x_6,y_6]
=\varepsilon_7m(At+B),
]
[
U=[x_6,w]
=\varepsilon_8[-kA-B+\varepsilon_7m(k-t)],
]
[
V=[w,y_6]
=\varepsilon_7\varepsilon_8m(t-k).
]

O raio atravessa o interior de (S_6) transversalmente se e somente se U e V tem o mesmo sinal de D, isto e,
[
\varepsilon_7 U>0,\qquad \varepsilon_7 V>0.
]

Defina (q=\varepsilon_7\varepsilon_8). As duas condicoes tornam-se:
[
-q(kA+B)-\varepsilon_8m(t-k)>0,
]
[
\varepsilon_8(t-k)>0.
]
Usando a segunda na primeira, a classificacao equivale a:
[
oxed{\varepsilon_7\varepsilon_8=-1,}
]
[
oxed{\varepsilon_8(t-k)>0,}
]
[
oxed{m\,\varepsilon_8(t-k)<kA+B.}
]

## Tabela dos quatro casos

1. ((\varepsilon_7,\varepsilon_8)=(+,+)): impossivel.
2. ((\varepsilon_7,\varepsilon_8)=(-,-)): impossivel.
3. ((\varepsilon_7,\varepsilon_8)=(+,-)): possivel apenas se
   [
   t<k,qquad m(k-t)<kA+B.
   ]
4. ((\varepsilon_7,\varepsilon_8)=(-,+)): possivel apenas se
   [
   t>k,qquad m(t-k)<kA+B.
   ]

Portanto, a obstrucao anterior elimina as orientacoes concordantes, mas nao elimina as orientacoes opostas. Nas orientacoes opostas, a direcao de (S_8) deve ficar do lado apropriado de (S_7) em relacao a (t=k), e a separacao angular ponderada deve satisfazer a cota acima.

## Alcance e proximo passo

Este e um teste necessario e suficiente apenas para o raio de (S_8) cruzar (S_6), sob os sinais e a parametrizacao especificados. Ainda faltam os testes de (S_1,\ldots,S_5), as exclusoes de concorrencia tripla e a compatibilidade com todas as condicoes anteriores.

A proxima etapa e testar as duas orientacoes opostas sobreviventes contra (S_5) e (S_4), mantendo os parametros (m,r,t,k) e sem normalizar separadamente os vetores.
