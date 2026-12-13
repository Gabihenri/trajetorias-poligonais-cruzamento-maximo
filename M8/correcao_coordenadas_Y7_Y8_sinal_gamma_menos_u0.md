# M8 — correcao da coordenada assinada de Y7 e Y8

## 1. Erro identificado

No arquivo `M8/coordenadas_assinadas_Y7_Y8_correcao_determinante_14.md`, foi escrito
[
y_7=u_0+\gamma_{47},\qquad y_8=u_0+\gamma_{48}.
]
Essa soma tem sinal incorreto.

## 2. Derivacao correta

Por definicao do parametro (u_0) da intersecao O dos suportes:
[
O=P_3+u_0v_4.
]
Os pontos de cruzamento no segmento S4 sao
[
Y_7=P_3+\gamma_{47}v_4,\qquad
Y_8=P_3+\gamma_{48}v_4.
]
Subtraindo O:
[
Y_7-O=(\gamma_{47}-u_0)v_4,
]
[
Y_8-O=(\gamma_{48}-u_0)v_4.
]
Logo, nas coordenadas sobre o suporte de S4 com origem O e diretor v4:
[
oxed{y_7=\gamma_{47}-u_0,\qquad
y_8=\gamma_{48}-u_0.}
]

## 3. Parametros gamma

As expressoes de cruzamento continuam:
[
\gamma_{47}=\frac{[v_4+v_5+v_6,v_7]}{[v_4,v_7]},
]
[
\gamma_{48}=\frac{[v_4+v_5+v_6+v_7,v_8]}{[v_4,v_8]}.
]
Pela propriedade de cruzamento proprio, (0<\gamma_{47},\gamma_{48}<1).

## 4. Consequencias

Os sinais de y7 e y8 sao determinados por comparar gamma47 e gamma48 com u0:
[
y_7>0\iff\gamma_{47}>u_0,\qquad
y_8>0\iff\gamma_{48}>u_0.
]
Nao se pode deduzir seus sinais apenas de gamma em (0,1), pois u0 pode estar dentro ou fora desse intervalo.

A identidade de ordem corrigida e:
[
\beta_{4j}-\alpha_{1j}
=\frac{(\gamma_{4j}-u_0)[v_1,v_4]}{[v_1,v_j]},
\quad j=7,8.
]
No ramo p>0, ([v_1,v_4]=-pb-a\lambda\rho X<0).

## 5. Estado

Esta correcao substitui exclusivamente a coordenada yj anterior. As formulas de gamma e o sinal de [v1,v4] permanecem validos. Nenhum dos quatro estratos de ordem foi eliminado nesta etapa.

Proximo passo: substituir as formulas de gamma47, gamma48 e u0 na identidade de ordem e verificar se a expressao resultante simplifica usando as identidades centrais e as condicoes (1,7),(1,8),(4,7),(4,8).
