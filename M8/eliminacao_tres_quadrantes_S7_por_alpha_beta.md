# M8 — eliminacao de tres quadrantes do bloco S7 pelas condicoes alpha e beta

## 1. Coordenadas dos denominadores

No ramo p>0, sejam
[
L=\lambda\rho X>0,\quad K=pb+aL>0,
\quad d_1=D_{17}=Lm+pn,\quad d_4=D_{47}=bm-an.
]
A inversa e
[
m=(ad_1+pd_4)/K,\qquad n=(bd_1-Ld_4)/K.
]

Os parametros relevantes sao
[
\alpha_{17}=H_{17}/d_1,qquad
\beta_{47}=K_{47}/d_4,
]
onde
[
H_{17}=C_xq-C_yp,
\quad K_{47}=Ab+a(1-B).
]

## 2. Sinais forcados

A admissibilidade exige
[
0<\alpha_{17}<1,\quad 0<\beta_{47}<1.
]
Como os numeradores nao podem ser zero, segue:
[
H_{17}d_1>0,\quad(d_1-H_{17})d_1>0,
]
[
K_{47}d_4>0,\quad(d_4-K_{47})d_4>0.
]
Em particular:
[
\boxed{\operatorname{sgn}(d_1)=\operatorname{sgn}(H_{17}),\quad
\operatorname{sgn}(d_4)=\operatorname{sgn}(K_{47}).}
]
Mais precisamente:
- se (H_{17}>0), entao (d_1>H_{17}>0);
- se (H_{17}<0), entao (d_1<H_{17}<0);
- se (K_{47}>0), entao (d_4>K_{47}>0);
- se (K_{47}<0), entao (d_4<K_{47}<0).

Logo, para valores fixados das variaveis centrais, somente um dos quatro quadrantes de ((d_1,d_4)) pode conter uma solucao admissivel. Os outros tres sao eliminados pelas duas condicoes de interioridade acima.

## 3. Nao degenerescencia

(H_{17}\ne0) e (K_{47}\ne0), pois os parametros alpha e beta sao estritamente positivos e os denominadores sao nao nulos. Assim, nao ha caso de fronteira com sinal zero.

## 4. Restricoes restantes no quadrante sobrevivente

Com
[
F=(Ub-Va)d_1+(-UL-Vp)d_4,
]
[
G=(-Mb-Na)d_1+(ML-Np)d_4,
]
e (U=p+C_x,V=q+C_y,M=a+A,N=1-b-B), as condicoes restantes sao:
[
Fd_1>0,\quad(Kd_1-F)d_1>0,
]
[
Gd_4>0,\quad(Kd_4-G)d_4>0.
]
Estas exigem (0<\lambda_{17}<1) e (0<\gamma_{47}<1). Ainda precisam ser testadas; nao se conclui que o quadrante sobrevivente seja viavel.

## 5. Relacao com a enumeracao anterior

A afirmacao anterior de que os quatro quadrantes sao possiveis apenas dizia respeito aos denominadores antes das condicoes de interioridade. Ela continua correta nesse sentido. O resultado atual mostra que, depois de impor alpha e beta, tres quadrantes ficam excluidos.

## 6. Proximo passo

Substituir (d_1,d_4) pelas variaveis positivas de margem:
[
d_1=\operatorname{sgn}(H_{17})(|H_{17}|+x),\quad
d_4=\operatorname{sgn}(K_{47})(|K_{47}|+y),\quad x,y>0,
]
e verificar se as quatro condicoes restantes de F,G podem ser satisfeitas. Isso converte a questao em viabilidade de quatro semiplanos no primeiro quadrante (x,y).
