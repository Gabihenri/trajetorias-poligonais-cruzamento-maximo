# M8 — condicoes exatas de (1,8) no cone angular e acoplamento com (4,8)

## Convencoes

No ramo angular:
[
v_7=(m,-tm),\quad v_8=(r,-kr),\quad m,r,t,k>0,
]
[
v_1=(p,-L),\quad L=\lambda\rho X>0,
]
e
[
C_x=1-a-A-X=-(h+A),\quad
C_y=1-b-B+\rho X.
]
Para sequencias quase otimas, (t,k\to1) e (L/p\to0). Logo:
[
D_{18}=r(L-pk)<0
]
eventualmente.

## Numeradores e parametros de (1,8)

Os numeradores corretos sao:
[
L_{18}=r[-k(p+C_x+m)+L-C_y+tm],
]
[
H_{18}=-L(C_x+m)-p(C_y-tm).
]
Assim:
[
\lambda_{18}=L_{18}/D_{18},\quad
\alpha_{18}=H_{18}/D_{18}.
]

Como (D_{18}<0), a interioridade equivale a:
[
D_{18}<L_{18}<0,\qquad D_{18}<H_{18}<0.
]

## Quatro desigualdades exatas

De (L_{18}<0):
[
\boxed{L-C_y-k(p+C_x)+m(t-k)<0.}
	ag{A}
]
De (L_{18}>D_{18}):
[
\boxed{kC_x+C_y+m(k-t)<0.}
	ag{B}
]
De (H_{18}<0):
[
\boxed{L(C_x+m)+p(C_y-tm)>0.}
	ag{C}
]
De (H_{18}>D_{18}):
[
\boxed{-L(C_x+m)-p(C_y-tm)-r(L-pk)>0.}
	ag{D}
]

Estas quatro desigualdades sao necessarias e suficientes para os dois cruzamentos (1,8) e a transversalidade (D_{18}<0).

## Combinacao imediata de (B) e (C)

Como (C_x=-(h+A)), a condicao (B) e:
[
C_y-k(h+A)+m(k-t)<0.
]
A condicao (C) e:
[
C_y-tm>\frac{L}{p}(h+A-m).
]
Logo, independentemente do sinal de (h+A-m), temos a cota estrita:
[
C_y>tm-\frac{L}{p}(h+A-m)
]
e
[
C_y<k(h+A)-m(k-t).
]
Portanto:
[
\boxed{
tm-\frac{L}{p}(h+A-m)
<
k(h+A)-m(k-t).
}
]
Esta e uma condicao necessaria combinando os dois parametros de (1,8). Nao foi simplificada descartando termos pequenos, pois (h+A-m) pode mudar de sinal.

## Combinacao com (4,8)

Do cruzamento (4,8), ja temos:
[
kA+B-1<m(k-t)<k(a+A)+b+B-1,
]
[
0<m<\frac{a+bA-aB}{at+b},
]
[
r>\frac{a+bA-aB-m(at+b)}{b+ak}.
]
As quatro condicoes (A)-(D) devem ser satisfeitas simultaneamente com estas tres. Em particular, (D) fornece outra restricao inferior para r:
[
r>\frac{L(C_x+m)+p(C_y-tm)}{L-pk},
]
quando o numerador e positivo? Como (L-pk<0), a forma segura e manter (D) como:
[
r(pk-L)>-L(C_x+m)-p(C_y-tm).
]
Se o lado direito for positivo, isso equivale a uma cota inferior positiva; se nao, a desigualdade pode ser automatica para r>0.

## Estado

A parametrizacao exata de (1,8) foi combinada com a faixa de (4,8). Nenhuma contradicao universal foi derivada. A etapa seguinte e analisar os sinais e a compatibilidade das cotas inferiores de r, preservando os casos em que seus numeradores podem ser negativos.
