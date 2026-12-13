# M8 — parametrizacao exata dos cruzamentos S1×S7 e S1×S8

## 1. Contexto e notacao sem ambiguidades

No ramo sobrevivente (p>0), mantemos
[
v_1=(p,q),quad q=-\lambda\rho X,quad
v_2=(-X,\rho X),quad v_3=(1,0),
]
[
v_4=(-a,-b),quad v_5=(0,1),quad v_6=(-A,-B),
]
com todos (a,b,A,B,X,\rho,\lambda,p>0) e (lambda>1).
Escrevemos os vetores finais como
[
v_7=(m,n),qquad v_8=(r,s).
]
Para evitar confundir a coordenada (s) de (v_8) com parametro de intersecao, os parametros de S1 serao denotados (sigma_{1j}), e os de Sj por (	au_{1j}).

Defina as coordenadas do deslocamento acumulado antes de (v_7):
[
C_x=1-a-A-X,qquad
C_y=1-b-B+\rho X.
]
Entao
[
R_{17}=P_6-P_0=(p+C_x,q+C_y).
]

## 2. Cruzamento S1×S7

O determinante dos vetores-direcao e
[
D_{17}=[v_1,v_7]=pn-qm
=pn+\lambda\rho Xm.
]
Os parametros sao
[
oxed{
\sigma_{17}=\frac{(p+C_x)n-(q+C_y)m}{D_{17}},
}
]
[
oxed{
\tau_{17}=\frac{(p+C_x)q-(q+C_y)p}{D_{17}}
=\frac{C_xq-C_yp}{D_{17}}.
}
]
A incidencia propria exige (D_{17}\ne0) e
[
0<\sigma_{17}<1,qquad 0<\tau_{17}<1.
]
Sem conhecer os sinais de m,n,D17, nao se deve multiplicar essas desigualdades por D17.

## 3. Cruzamento S1×S8

Agora
[
R_{18}=R_{17}+v_7=(p+C_x+m,q+C_y+n),
]
e
[
D_{18}=[v_1,v_8]=ps-qr
=ps+\lambda\rho Xr.
]
Os parametros sao
[
oxed{
\sigma_{18}=\frac{(p+C_x+m)s-(q+C_y+n)r}{D_{18}},
}
]
[
oxed{
\tau_{18}=\frac{(p+C_x+m)q-(q+C_y+n)p}{D_{18}}
=\frac{(C_x+m)q-(C_y+n)p}{D_{18}}.
}
]
A incidencia propria exige (D_{18}\ne0) e
[
0<\sigma_{18}<1,qquad 0<\tau_{18}<1.
]

## 4. Restricao de nao concorrencia em S1

Os cruzamentos S1×S7 e S1×S8 ocorrem ambos em S1. A ausencia de concorrencia tripla implica
[
oxed{\sigma_{17}\ne\sigma_{18}.}
]
Da mesma forma, os parametros (sigma_{14},sigma_{15},sigma_{16},sigma_{17},sigma_{18}) devem ser todos distintos dois a dois, pois representam cinco pontos de cruzamento distintos sobre S1.

## 5. O que ainda nao se conclui

As formulas mostram exatamente onde entram (m,n,r,s), mas nao produzem, sem as condicoes de cruzamento entre os segmentos finais e os segmentos centrais, uma cota independente para (ho). Em particular, os sinais de (m,n,r,s) nao foram fixados pelas hipoteses ja registradas.

A restricao de cinco parametros distintos em S1 e combinatoria/ordenal; nao se deve convertê-la em uma ordem especifica sem demonstracao.

## 6. Proximo passo

Combinar as quatro incidencias finais (1,7), (1,8), (4,7), (4,8) e a identidade de nao concorrencia, eliminando (m,n,r,s) se possivel. A analise deve preservar os sinais de (D_{17}) e (D_{18}) ou separa-los em casos.
