# M8 — Caso B: cruzamentos S3×S5 e S3×S6 no retorno central

## Hipóteses já estabelecidas no ramo

Assuma o resultado anterior:
[
P_4^*=P_6^*,\qquad S_5^*=S_6^*
]
como conjuntos. Os dois segmentos-limite estão contidos na mesma reta vertical \ell_{56}. A direção-limite de S3 é π/4.

## Pontos de cruzamento

Para cada n, sejam:
[
X_{35,n}=S_{3,n}\cap S_{5,n},\qquad
X_{36,n}=S_{3,n}\cap S_{6,n}.
]
Os cruzamentos são próprios por admissibilidade. Após extrair uma subsequência comum, os pontos convergem:
[
X_{35,n}\to Z_{35},\qquad X_{36,n}\to Z_{36}.
]
Pela convergência dos segmentos fechados:
[
Z_{35}\in S_3^*\cap S_5^*,\qquad
Z_{36}\in S_3^*\cap S_6^*.
]

Como S5*=S6*, os dois pontos pertencem a S3*∩S5*.

## Unicidade da interseção-limite

Se S3* não degenera, seu suporte tem direção π/4, distinta da direção vertical de \ell_{56}. Portanto, o suporte de S3* e \ell_{56} se intersectam em um único ponto. Como Z35 e Z36 pertencem a essa interseção:
[
\boxed{Z_{35}=Z_{36}=:Z.}
]
Se S3* degenera, ambos os pontos pertencem ao conjunto unitário S3*, e a mesma igualdade vale.

Assim, independentemente de degenerações:
[
\boxed{X_{35,n}\to Z,\qquad X_{36,n}\to Z}
]
ao longo da subsequência escolhida.

## O que isso não permite concluir

Não se pode concluir que os cruzamentos finitos X35,n e X36,n sejam iguais; isso violaria a ausência de concorrência tripla quando S3, S5 e S6 fossem distintos e não degenerados. Tampouco se pode concluir que S3* contém todo o segmento central: a interseção de uma reta de direção π/4 com a reta vertical é, no máximo, um ponto.

O fato correto é que dois cruzamentos distintos, um com S5,n e outro com S6,n, colapsam para o mesmo ponto Z no limite. Isso é compatível com a convergência S5,n,S6,n para o mesmo segmento-limite.

## Próxima questão

A incidência S4×S6 tem ponto-limite P4*=P6*. Assim, o cruzamento de S4,n com S6,n colapsa para P4*. Já os cruzamentos S3×S5 e S3×S6 colapsam para Z. A questão restante é localizar Z em relação a P4* e P5*, e verificar se as posições relativas dos três cruzamentos em cada trajetória finita impõem uma ordem incompatível.
