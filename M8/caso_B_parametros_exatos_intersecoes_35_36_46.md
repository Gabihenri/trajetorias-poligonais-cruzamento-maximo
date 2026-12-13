# M8 — Caso B: parâmetros exatos de interseção para S3×S5, S3×S6 e S4×S6

## Convenção

Use:
[
u=P_3-P_2,quad e=P_4-P_3,quad
v=P_5-P_4,quad w=P_6-P_5.
]
Os segmentos são:
[
S_3: P_3-\lambda u,\quad 0<\lambda<1;
]
[
S_4: P_3+\alpha e,\quad 0<\alpha<1;
]
[
S_5: P_3+e+\mu v,\quad 0<\mu<1;
]
[
S_6: P_3+e+v+\nu w,\quad 0<\nu<1.
]
Escreva [x,y] para o determinante orientado. As fórmulas abaixo pressupõem os denominadores não nulos; denominador zero significa suportes paralelos ou coincidentes e precisa ser tratado separadamente. Em cruzamento próprio, os suportes não podem ser paralelos.

## 1. Interseção S3×S5

A equação é:
[
-\lambda u=e+\mu v.
]
Tomando determinantes:
[
\boxed{\lambda_{35}=-\frac{[e,v]}{[u,v]},\qquad
\mu_{35}=-\frac{[u,e]}{[u,v]}.}
]
Cruzamento próprio equivale a:
[
\boxed{0<-\frac{[e,v]}{[u,v]}<1,\qquad
0<-\frac{[u,e]}{[u,v]}<1.}
]

## 2. Interseção S3×S6

A equação é:
[
-\lambda u=e+v+\nu w.
]
Logo:
[
\boxed{\lambda_{36}=-\frac{[e+v,w]}{[u,w]},\qquad
\nu_{36}=-\frac{[u,e+v]}{[u,w]}.}
]
Cruzamento próprio equivale a:
[
\boxed{0<-\frac{[e+v,w]}{[u,w]}<1,\qquad
0<-\frac{[u,e+v]}{[u,w]}<1.}
]

## 3. Interseção S4×S6

A equação é:
[
\alpha e=e+v+\nu w.
]
Logo:
[
\boxed{\alpha_{46}=\frac{[e+v,w]}{[e,w]},\qquad
\nu_{46}=-\frac{[e,v]}{[e,w]}.}
]
Cruzamento próprio equivale a:
[
\boxed{0<\frac{[e+v,w]}{[e,w]}<1,\qquad
0<-\frac{[e,v]}{[e,w]}<1.}
]

## 4. Eliminação imediata de um parâmetro

As fórmulas revelam uma identidade exata:
[
\boxed{\lambda_{36}=-\frac{[e+v,w]}{[u,w]}}
]
e
[
\boxed{\alpha_{46}=\frac{[e+v,w]}{[e,w]}}.
]
Portanto:
[
\boxed{\frac{\lambda_{36}}{\alpha_{46}}
=-\frac{[e,w]}{[u,w]}.}
]
Isso relaciona a posição do cruzamento S3×S6 ao cruzamento S4×S6 sem depender dos vetores v no numerador.

Também:
[
\boxed{\frac{\mu_{35}}{\nu_{46}}
=\frac{[u,e][e,w]}{[u,v][e,v]}}
]
quando os denominadores são não nulos.

## 5. Leitura assintótica

No retorno-limite:
- u e e tornam-se paralelos (direção projetiva π/4);
- v e w tornam-se paralelos (direção projetiva π/2);
- [u,e]→0 e [v,w]→0.

Mas [e,w] e [u,v] tendem a determinantes não nulos se os comprimentos-limite correspondentes forem positivos. As fórmulas mostram então:
- μ35→0, se [u,v] tem limite não nulo;
- ν46→0, se [e,w] tem limite não nulo;
- λ35 e λ36 dependem de razões entre determinantes que podem ter escalas diferentes.

Não se deve supor que os comprimentos-limite sejam positivos: os casos degenerados exigem subdivisão.

## 6. Status

As expressões são equivalentes a cruzamentos próprios para os três pares, sob não paralelismo dos suportes. Elas substituem as condições de lado, pois incorporam simultaneamente a interioridade nos dois segmentos.

Ainda não há contradição: as variáveis determinantes não são independentes, e as relações de fechamento dos vetores e as incidências envolvendo S7,S8 precisam ser incorporadas. Próxima tarefa: usar os intervalos simultâneos para comparar as posições de P4 e P6 sobre a reta quase suporte de S3 e sobre a reta quase suporte de S4.
