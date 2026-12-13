# M8 — dependencia exata entre beta47 e beta48 nos ramos opostos

## Convencoes

[
v_4=(-a,-b),\quad v_6=(-A,-B),\quad
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),
]
com (a,b,A,B,m,t,k,r>0), (\varepsilon\in\{+1,-1\}), e (at+b>0), (ak+b>0).

Defina
[
K_{47}=a+bA-aB.
]

## 1. Parametro beta47

O determinante orientado do par (v_4,v_7) e
[
[v_4,v_7]=\varepsilon m(at+b).
]
O numerador do parametro no segmento (S_7) e (K_{47}). Portanto
[
\boxed{\beta_{47}=\frac{K_{47}}{\varepsilon m(at+b)}}.
]
Assim,
[
0<\beta_{47}<1
\iff
\boxed{0<\varepsilon K_{47}<m(at+b)}.
]

## 2. Parametro beta48

O recálculo para orientacoes opostas deu
[
\boxed{
\beta_{48}
=\frac{m(at+b)-\varepsilon K_{47}}{r(ak+b)}.
}
]
Como (r(ak+b)>0), a condicao
[
0<\beta_{48}<1
]
equivale a
[
0<m(at+b)-\varepsilon K_{47}<r(ak+b).
]

Mas a primeira desigualdade e exatamente
[
\varepsilon K_{47}<m(at+b),
]
que ja decorre de (\beta_{47}<1). A positividade de beta48 nao acrescenta restricao.

A unica condicao nova e a cota de comprimento:
[
\boxed{
r>\frac{m(at+b)-\varepsilon K_{47}}{ak+b}.
}
]
O numerador e estritamente positivo por (0<\beta_{47}<1).

## 3. Leitura por ramo

- Se (\varepsilon=+1), (0<K_{47}<m(at+b)), e a cota e (r>[m(at+b)-K_{47}]/(ak+b)).
- Se (\varepsilon=-1), (-m(at+b)<K_{47}<0), e a cota e (r>[m(at+b)+K_{47}]/(ak+b)).

Os dois ramos obedecem a mesma identidade estrutural.

## 4. Consequencia para a estrategia

A combinacao de beta47 e beta48 nao elimina nenhum dos ramos de orientacao. Ela mostra que:
1. o sinal de (K_{47}) e fixado por (\varepsilon);
2. a positividade de beta48 e redundante;
3. a desigualdade superior beta48<1 apenas exige que o comprimento de (v_8) seja suficientemente grande.

Isso nao prova que o segmento (S_8) cruze todos os outros segmentos: ainda faltam as condicoes de cruzamento com (S_1,S_2,S_3), alem das exclusoes de concorrencia tripla. A cota de r nao pode ser usada isoladamente para concluir viabilidade global.
