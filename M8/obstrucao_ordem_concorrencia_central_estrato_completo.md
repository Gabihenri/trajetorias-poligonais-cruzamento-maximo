# M8 — obstrucao de ordem no estrato completo: concorrencia das quatro retas

## 1. Lema de ordem

Sejam (a,b,z\in\mathbb R). Se os dois intervalos ([a,z]) e ([z,b]) contem simultaneamente (a) e (b), entao:
[
a=b.
]
Com efeito, se (a<b), a inclusao (b\in[a,z]) implica (z\ge b), enquanto (a\in[z,b]) implica (z\le a), contradicao. O caso (b<a) e simetrico.

## 2. Aplicacao ao bloco diagonal (S_3,S_4)

Na normalizacao:
[
L_H:y=0,\quad L_Q:y=x-p,\quad L_K:x=r,\quad L_R:y=-x+s,
]
temos:
[
P_2^*=(p,0),\quad P_4^*=(r,r-p).
]
Use a coordenada (x) sobre (L_Q), e denote por (z=x(P_3^*)) a coordenada do vertice comum a (S_3^*,S_4^*).

Logo:
[
J_3=[p,z],\qquad J_4=[z,r]
]
como intervalos nao orientados.

As incidencias obrigatorias implicam que ambos contem (p) e (r):
- (p) e o extremo (P_2^*), e tambem pertence a (S_4^*) pela incidencia do par ((2,4));
- (r) e o extremo (P_4^*), e tambem pertence a (S_3^*) pelas incidencias ((3,5)) e ((3,6)).

Pelo lema de ordem:
[
\boxed{p=r.}
]

## 3. Aplicacao ao bloco vertical (S_5,S_6)

Na reta (L_K:x=r), use a coordenada (y). Os extremos compartilhados sao:
[
P_4^*: y=r-p,\qquad P_6^*: y=s-r.
]
Se (w=y(P_5^*)), entao:
[
J_5=[r-p,w],\qquad J_6=[w,s-r].
]
As incidencias obrigatorias implicam que ambos os intervalos contem (r-p) e (s-r):
- (r-p) e o extremo (P_4^*), e pertence tambem a (S_6^*) pela incidencia ((4,6));
- (s-r) e o extremo (P_6^*), e pertence tambem a (S_5^*) pelas incidencias ((5,7)) e ((5,8)).

Pelo lema:
[
r-p=s-r,
quad\text{isto e}\quad
2r=p+s.
]
Com (p=r), segue:
[
\boxed{s=r=p.}
]

## 4. Consequencia geometrica

No estrato completo, os tres parametros das retas-suporte coincidem:
[
p=r=s.
]
Portanto:
[
P_2^*=P_4^*=P_6^*=(p,0),
]
e as quatro retas (L_H,L_Q,L_K,L_R) passam pelo mesmo ponto.

Todas as incidencias obrigatorias entre blocos colapsam, no limite, para essa concorrencia central. Isso e compativel com o limite de sequencias admissiveis: a proibicao de concorrencia tripla vale em cada membro da sequencia, nao necessariamente no limite.

## 5. Alcance e ressalvas

O resultado vale apenas para o estrato completo (I_+=\{1,\ldots,8\}), no qual os oito segmentos-limite sao nao degenerados e cada par de retas-suporte entre grupos distintos tem intersecao unica.

Nao se conclui que o estrato completo e impossivel. A concorrencia central e uma configuracao-limite degenerada que ainda pode, em principio, ser desfeita por perturbacoes de primeira ordem.

Os estratos com segmentos colapsados continuam sem classificacao geometrica.

## 6. Proximo passo

Estudar a perturbacao em torno da concorrencia central: escrever as quatro retas como pequenas perturbacoes de retas concorrentes e impor os 21 cruzamentos proprios. O objetivo e obter um sistema de sinais/ordem para os parametros de intersecao e testar se ele e contraditorio.
