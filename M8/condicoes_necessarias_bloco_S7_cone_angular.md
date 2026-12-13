# M8 — condicoes necessarias conjuntas do bloco S7 no cone angular correto

## 1. Regime e notacao

Usamos
[
v_1=(p,-L),\quad L=\lambda\rho X>0,
\qquad v_4=(-a,-b),\quad
v_7=(m,n)=(1,-t),
]
com (p,a,b,t>0), (t\to1) no limite angular de (S_7), e (L/p\to0) para (S_1) tender a horizontal. Defina:
[
C_x=1-a-A-X,\quad C_y=1-b-B+\rho X.
]
O estudo abaixo considera o ramo (m>0,n<0). Escalar (v_7) positivamente nao altera os parametros de interseccao.

## 2. Cruzamento (1,7)

Os denominadores e numeradores sao:
[
D_{17}=L-pt,
]
[
L_{17}=L-C_y-t(p+C_x),
qquad H_{17}=-LC_x-pC_y.
]
Como (L/p\to0) e (t\to1), eventualmente (D_{17}<0). A interioridade (0<\alpha_{17}=H_{17}/D_{17}<1) equivale a:
[
H_{17}<0,\qquad D_{17}-H_{17}<0.
]
Isto da as condicoes exatas:
[
LC_x+pC_y>0,
]
[
p(C_y-t)+L(C_x+1)>0.
]
A interioridade (0<\lambda_{17}=L_{17}/D_{17}<1) equivale a:
[
L-C_y-t(p+C_x)<0,
]
[
C_y+tC_x<0.
]
Em particular, para (L/p\to0), as condicoes implicam assintoticamente:
[
C_y\ge0,qquad C_y\le t,
qquad C_y+tC_x<0,
]
com as desigualdades exatas acima preservadas quando algum limite e zero. Se (C_y) permanece afastado de zero, entao (C_y>0); se (C_y\to0), o termo (LC_x) precisa ser mantido.

## 3. Cruzamento (4,7)

Temos:
[
D_{47}=b+at>0,
]
[
G_{47}=t(a+A)-1+b+B,
]
[
K_{47}=Ab+a(1-B).
]
A interioridade (0<\beta_{47}=K_{47}/D_{47}<1) exige:
[
0<K_{47}<b+at.
]
A interioridade (0<\gamma_{47}=G_{47}/D_{47}<1) exige:
[
t(a+A)+b+B>1,
]
[
1-B-tA>0.
]
Em particular:
[
oxed{B+tA<1.}
]
Esta condicao e mais forte que (B<1).

## 4. Condicoes conjuntas necessarias

No limite (t\to1), (L/p\to0), qualquer familia que satisfaca os dois cruzamentos deve obedecer, em forma limite:
[
0\le C_y\le1,qquad C_y+C_x\le0,
]
e
[
A+B\le1,qquad a+A+b+B\ge1,
]
alem de (K_{47}\ge0) e (K_{47}\le a+b).
Estas sao condicoes necessarias de limite, nao suficientes. Para familias com margens uniformes, as desigualdades correspondentes sao estritas.

Substituindo (C_x,C_y), a condicao (C_y+tC_x<0) e exatamente:
[
1-b-B+\rho X+t(1-a-A-X)<0,
]
ou
[
X(t-\rho)>1-b-B+t(1-a-A).
]
Esta forma pode ser combinada com as identidades centrais e com a exigencia (L/p\to0).

## 5. Conclusao e limites

O bloco S7 fornece agora uma colecao de condicoes exatas e de limite que acoplam os parametros centrais:
- (B+tA<1);
- (t(a+A)+b+B>1);
- (LC_x+pC_y>0);
- (p(C_y-t)+L(C_x+1)>0);
- (C_y+tC_x<0);
- (L-C_y-t(p+C_x)<0);
- (0<Ab+a(1-B)<b+at).

Nao se obteve contradicao universal. O ganho e reduzir a procura de novos parametros centrais a este sistema necessario, antes de resolver S8. As condicoes devem ser aplicadas com (t\to1) e (L/p\to0), sem descartar os termos pequenos quando (C_x) ou (C_y) tambem tendem a zero.
