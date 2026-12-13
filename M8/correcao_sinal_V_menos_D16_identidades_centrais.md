# M8 — correcao de sinal em V-D16 e substituicao das identidades centrais

## 1. Correcao necessaria

No arquivo anterior `M8/cruzamento_16_ramo_positivo_formulas_exatas.md`, a expressao de (V-D_{16}) foi escrita com o sinal incorreto no termo proporcional a p. A subtracao correta e:
[
V-D_{16}
=\rho X(\lambda h-p+\lambda A)+p(B-1+b).
]
Como (p>0), o termo correto e (p(B-(1-b))), nao (p(1-b-B)).

## 2. Identidade central resolve esse termo

Da identidade central
[
d(1-eb)=f(1-b)
]
e (B=(1-eb)/f), segue:
[
B=\frac{1-b}{d}.
]
Logo:
[
oxed{
B-(1-b)=\frac{(1-b)(1-d)}d>0.
}
]
Portanto:
[
oxed{
V-D_{16}
=\rho X(\lambda h-p+\lambda A)
+p\frac{(1-b)(1-d)}d.
}
]
O segundo termo e estritamente positivo. Se (p\le\lambda h+\lambda A), o primeiro tambem e nao negativo e a condicao (V-D_{16}>0) e automatica. Se (p>\lambda(h+A)), a condicao equivale a cota superior:
[
\rho<
\frac{p(1-b)(1-d)}
{dX[p-\lambda(h+A)]}.
]
Assim, essa incidencia nao fornece cota inferior para rho.

## 3. A outra diferenca

A formula (U-D_{16}) do arquivo anterior estava correta:
[
oxed{
U-D_{16}=B(h-b)+A(1-b)+\rho XA.
}
]
Substituindo:
[
U-D_{16}
=\frac{1-eb}{f}(h-b)
+\frac{ea}{f}(1-b)
+\rho X\frac{ea}{f}.
]
Multiplicando por (f>0):
[
oxed{
(1-eb)(h-b)+ea(1-b)+\rho Xea>0.
}
]
Esta e a forma sem denominadores. Como (h-b) pode ter qualquer sinal, nao ha conclusao automatica.

## 4. Conclusao

A correcao de sinal e essencial: (V-D_{16}) recebe um termo positivo determinado pela identidade central. A condicao passa a ser automatica em uma faixa de p e, fora dela, fornece apenas uma cota superior de rho.

A condicao (U-D_{16}>0) fica reduzida a uma desigualdade escalar simples, que ainda precisa ser combinada com outras incidencias. Nenhuma contradicao geral para o ramo (p>0) foi obtida.

## 5. Proximo passo

Combinar
[
(1-eb)(h-b)+ea(1-b)+\rho Xea>0
]
com (L-N>0), a cota de rho de (2,4)/(2,5), e as incidencias (1,7),(1,8). Nao reutilizar a expressao antiga de (V-D_{16}).
