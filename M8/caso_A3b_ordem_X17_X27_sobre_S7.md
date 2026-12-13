# M8 — Caso A3b: fórmula correta para a ordem de X17 e X27 sobre S7

## Correção da versão anterior

A expressão anterior usava indevidamente o mesmo vetor r=P1−P6 para os dois segmentos iniciais. Como S1 começa em P0 e S2 começa em P1, os vetores de referência precisam ser diferentes. A fatoração anterior por [u1,u2] é inválida e deve ser desconsiderada.

## Notação

Em cada trajetória finita:
[
u_1=P_1-P_0,\
u_2=P_2-P_1,\
w_7=P_7-P_6,\
a_7=P_0-P_6.
]
Use [a,b]=a_xb_y−a_yb_x.

## Parâmetros corretos

Para X17=S1∩S7, resolva P6+t17w7=P0+s u1:
[
t_{17}=\frac{[a_7,u_1]}{[w_7,u_1]}.
]
Para X27=S2∩S7:
[
t_{27}=\frac{[a_7+u_1,u_2]}{[w_7,u_2]}.
]
Os denominadores são não nulos por transversalidade dos cruzamentos próprios. Ambos os parâmetros pertencem a (0,1).

## Diferença exata

[
\boxed{
t_{17}-t_{27}=
\frac{
[a_7,u_1][w_7,u_2]
-[a_7+u_1,u_2][w_7,u_1]
}{
[w_7,u_1][w_7,u_2]
}.
}
]
Expandindo o segundo determinante:
[
[a_7+u_1,u_2]=[a_7,u_2]+[u_1,u_2].
]
Não há, em geral, fator comum [u1,u2] que permita a fatoração publicada anteriormente.

## Consequência

A ordem de X17 e X27 sobre S7 é determinada pelo sinal da expressão exata acima. As incidências-limite conhecidas não fixam esse sinal. A comparação com S8 deve ser refeita usando a mesma correção de ponto inicial.

## Classificação

A fórmula corrigida é uma identidade algébrica. A identidade simplificada da versão anterior fica revogada. Nenhuma conclusão sobre coincidência/oposição das ordens em S7 e S8 deve ser mantida com base naquela fatoração.
