# M8 — coordenada assinada dos cruzamentos em S4 e correcao do determinante [v1,v4]

## 1. Correcao de sinal obrigatoria

Na identidade anterior foi escrito
[
[v_1,v_4]=-pb+\lambda\rho Xa.
]
Isso esta errado. Com
[
v_1=(p,-\lambda\rho X),\qquad v_4=(-a,-b),
]
o determinante correto e
[
\boxed{[v_1,v_4]=-pb-a\lambda\rho X<0.}
]
A conclusao de que o sinal era desconhecido deve ser retirada. No ramo p>0, o sinal e estritamente negativo.

## 2. Intersecao O dos suportes de S1 e S4

Tomamos P0=(0,0), como na parametrizacao. O ponto P3 e
[
P_3=v_1+v_2+v_3.
]
Como O pertence ao suporte de S1 e ao suporte de S4, escrevemos
[
O=t_0v_1=P_3+u_0v_4.
]
Tomando determinante com v1:
[
0=[v_1,P_3]+u_0[v_1,v_4].
]
Logo
[
u_0=-\frac{[v_1,P_3]}{[v_1,v_4]}.
]
Calculando:
[
[v_1,P_3]=[v_1,v_2]+[v_1,v_3]
=\rho X(p-\lambda X+\lambda).
]
Portanto
[
\boxed{
u_0=
-\frac{\rho X(p-\lambda X+\lambda)}
{-pb-a\lambda\rho X}.
}
]
O sinal de u0 depende do numerador e nao deve ser presumido.

## 3. Coordenadas dos pontos Y7 e Y8 no suporte de S4

Denote por \(\gamma_{47}\in(0,1)\) e \(\gamma_{48}\in(0,1)\) os parametros dos cruzamentos Y7=S4∩S7 e Y8=S4∩S8 medidos em S4 a partir de P3. Entao
[
Y_7=P_3+\gamma_{47}v_4,qquad
Y_8=P_3+\gamma_{48}v_4.
]
Na coordenada afim sobre a reta de S4 com origem O e diretor v4:
[
\boxed{y_7=u_0+\gamma_{47},\qquad
y_8=u_0+\gamma_{48}.}
]
As formulas exatas para esses parametros sao
[
\gamma_{47}=\frac{[v_4+v_5+v_6,v_7]}{[v_4,v_7]},
]
[
\gamma_{48}=\frac{[v_4+v_5+v_6+v_7,v_8]}{[v_4,v_8]}.
]
As condicoes de cruzamento proprio asseguram que ambos estao em (0,1).

## 4. Identidade de ordem corrigida

Sejam \(\alpha_{1j}\in(0,1)\) os parametros de Xj=S1∩Sj medidos em Sj, e \(\beta_{4j}\in(0,1)\) os parametros de Yj=S4∩Sj medidos no mesmo Sj. A identidade vetorial
[
Y_j-X_j=(\beta_{4j}-\alpha_{1j})v_j
]
e, tomando determinante com v1,
[
y_j[v_1,v_4]=(\beta_{4j}-\alpha_{1j})[v_1,v_j].
]
Como [v1,v4]<0:
[
\boxed{
\operatorname{sgn}(\beta_{4j}-\alpha_{1j})
=-\operatorname{sgn}(y_j)\operatorname{sgn}([v_1,v_j]).
}
]
Para j=7,8:
[
\boxed{
\beta_{47}-\alpha_{17}
=\frac{(u_0+\gamma_{47})(-pb-a\lambda\rho X)}
{pn+\lambda\rho Xm},
}
]
[
\boxed{
\beta_{48}-\alpha_{18}
=\frac{(u_0+\gamma_{48})(-pb-a\lambda\rho X)}
{ps+\lambda\rho Xr}.
}
]
Essas identidades ligam as ordens dos cruzamentos nos segmentos finais aos parametros de S4 e aos determinantes finais.

## 5. O que foi e nao foi provado

- O sinal de [v1,v4] e negativo, sem casos, no ramo p>0.
- Os sinais de y7,y8 dependem de u0+gamma47 e u0+gamma48; continuam em aberto.
- Os sinais de [v1,v7] e [v1,v8] tambem continuam em aberto.
- Portanto, ainda nao se elimina nenhum dos quatro estratos de ordem.
- A expressao antiga do sinal de [v1,v4] deve ser considerada substituida por esta.

## 6. Proximo passo

Usar as formulas explicitas de \(\gamma_{47},\gamma_{48}\) e as expressoes de \(\alpha_{17},\alpha_{18},\beta_{47},\beta_{48}\) para eliminar m,n,r,s por determinantes. Preservar a distincao entre parametros medidos em S4 e parametros medidos em S7/S8.
