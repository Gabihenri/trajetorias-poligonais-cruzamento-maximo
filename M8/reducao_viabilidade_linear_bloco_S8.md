# M8 — reducao de viabilidade linear do bloco S8

## 1. Variaveis e deslocamentos

Mantemos
[
v_1=(p,q),\quad q=-\lambda\rho X,
\quad v_4=(-a,-b),\quad
v_7=(m,n),\quad v_8=(r,s),
]
e
[
C_x=1-a-A-X,\qquad C_y=1-b-B+\rho X.
]

## 2. Parametros dos cruzamentos (1,8) e (4,8)

Defina
[
D_{18}=ps-qr=ps+\lambda\rho Xr,
]
[
L_{18}=(p+C_x+m)s-(q+C_y+n)r,
]
[
H_{18}=(C_x+m)q-(C_y+n)p.
]
Entao:
[
\lambda_{18}=L_{18}/D_{18},\qquad
\alpha_{18}=H_{18}/D_{18}.
]

Para o cruzamento (4,8), defina
[
D_{48}=[v_4,v_8]=br-as,
]
[
G_{48}=(-a-A+m)s-(1-b-B+n)r,
]
[
K_{48}=a+bA-aB+an-bm.
]
Entao:
[
\gamma_{48}=G_{48}/D_{48},\qquad
\beta_{48}=K_{48}/D_{48}.
]

A formula de K48 decorre diretamente de
[
[R_{48},v_4],\quad R_{48}=v_4+v_5+v_6+v_7
=(-a-A+m,1-b-B+n).
]

## 3. Condicoes exatas de interioridade

Os quatro cruzamentos sao proprios se e somente se
[
L_{18}D_{18}>0,\
(D_{18}-L_{18})D_{18}>0,\
H_{18}D_{18}>0,\
(D_{18}-H_{18})D_{18}>0,
]
[
G_{48}D_{48}>0,\
(D_{48}-G_{48})D_{48}>0,\
K_{48}D_{48}>0,\
(D_{48}-K_{48})D_{48}>0.
]

Fixados os sinais de (D_{18}) e (D_{48}), estas oito condicoes sao desigualdades lineares estritas em (r,s). Portanto, para cada um dos quatro pares de sinais, a viabilidade simultanea de (1,8) e (4,8) e um problema de viabilidade de semiplanos abertos em R².

## 4. Acoplamento com S7

O bloco S7 produz semiplanos em (m,n); o bloco S8 produz semiplanos em (r,s), mas os coeficientes do segundo dependem de m,n. Logo nao sao dois problemas independentes: deve-se primeiro escolher um ponto (m,n) viavel para S7 e, em seguida, testar a viabilidade de (r,s) no sistema S8 correspondente.

A nao concorrencia tripla impoe ainda:
[
\alpha_{17}\ne\beta_{47},\qquad
\alpha_{18}\ne\beta_{48},
]
e
[
\gamma_{47}\ne\gamma_{48}.
]
As duas primeiras desigualdades evitam que S1,S4,Sj concorram; a terceira evita que S4,S7,S8 concorram. Tambem deve ser imposta a nao concorrencia de S1,S7,S8, equivalente a (λ_{17}\ne\lambda_{18}).

## 5. Cuidado com o criterio de viabilidade

A intersecao de semiplanos abertos pode ser vazia, limitada ou ilimitada. A verificacao deve ser exata, por sinais e determinantes dos vetores normais ou por programacao linear estrita com margem positiva apos uma normalizacao. Uma busca numerica nao substitui a prova.

## 6. Estado e proximo passo

Foi obtida a forma explicita do bloco S8. Nenhum estrato foi eliminado. O proximo passo e construir o sistema conjunto em (m,n,r,s), com os quatro pares de sinais de denominadores e as quatro desigualdades de nao concorrencia.
