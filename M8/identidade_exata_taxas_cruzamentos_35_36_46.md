# M8 — identidade vetorial exata para os cruzamentos 35, 36 e 46

## 1. Notacao e parametros de extremidade

Considere, para cada n, os vetores consecutivos
[
u=v_3,quad E=v_4,quad v=v_5,quad w=v_6.
]
Os tres cruzamentos proprios fornecem parametros em (0,1):
[
P_2+s_{35}u=P_4+t_{35}v,
]
[
P_2+s_{36}u=P_5+t_{36}w,
]
[
P_3+s_{46}E=P_5+t_{46}w.
]
Como (P_4=P_2+u+E), (P_5=P_2+u+E+v) e (P_3=P_2+u), definimos
[
a=1-s_{35}, b=t_{35}, c=1-s_{36}, d=t_{36},e=1-s_{46}, f=t_{46}.
]
Todos pertencem a (0,1), e a analise-limite anterior implica
[
a,b,c,1-d,e,1-flongrightarrow0.
]

## 2. Tres identidades vetoriais exatas

Reorganizando cada equacao, sem aproximacao:
[
oxed{E=-a u-bv} 	ag{I}
]
[
oxed{E=-c u-v-dw} 	ag{II}
]
[
oxed{eE+v+fw=0.} 	ag{III}
]

Subtrair (I) e (II) fornece:
[
oxed{(c-a)u+(1-b)v+dw=0.} 	ag{IV}
]
Substituir (I) em (III) fornece:
[
oxed{ea,u+(1-eb)v+fw=0.} 	ag{V}
]
Estas identidades sao necessarias para qualquer configuracao admissivel do nucleo.

## 3. Consequencia escalar por determinantes

Tomando determinante de (IV) com (v), e de (V) com (v):
[
(c-a)[u,v]+d[w,v]=0,
]
[
ea[u,v]+f[w,v]=0.
]
Como (u) e (v) nao sao paralelos em uma vizinhanca suficientemente pequena do limite, ([u,v]\ne0). Eliminando ([w,v]/[u,v]), obtemos a identidade exata:
[
oxed{d,e,a=f(c-a).} 	ag{VI}
]
Logo:
[
oxed{c-a=\frac{dea}{f}>0.}
]
Em particular, (c>a) em toda configuracao suficientemente proxima do limite (na verdade, sempre que os tres cruzamentos e os denominadores acima estejam definidos).

Esta e uma restricao de primeira ordem genuina: a distancia (1-s_{36}) deve exceder (1-s_{35}) por exatamente (dea/f).

## 4. Auditoria de sinais e limites

Como (a,d,e,f>0), a identidade implica (c>a). Com os limites conhecidos, isso nao contradiz por si so (a,c\to0). Ela tambem mostra:
[
\frac{c-a}{a}=\frac{de}{f}\longrightarrow0,
]
pois (d\to1), (e\to0), (f\to1). Portanto (c/a\to1).

A identidade (IV) tambem implica:
[
\frac{[w,v]}{[u,v]}=-\frac{c-a}{d}
=-\frac{ea}{f}.
]
Assim, o paralelismo assintotico de (w) e (v) tem taxa ligada diretamente a (a e), nao apenas a uma convergencia angular qualitativa.

## 5. O que ainda nao foi provado

A identidade (VI) e uma condicao necessaria, nao uma contradicao. Nao elimina o estrato completo. Para avancar, sera preciso combinar a relacao com os cruzamentos envolvendo S1,S2,S7,S8, ou com a condicao de que os pontos de cruzamento sejam distintos e nao haja concorrencia tripla.

## 6. Status

Resultado novo: identidade exata (dea=f(c-a)), com (c>a) e (c/a\to1). A derivacao usa apenas as tres incidencias proprias do nucleo e a geometria afim dos vertices.
