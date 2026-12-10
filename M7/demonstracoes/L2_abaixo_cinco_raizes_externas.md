# L2 abaixo de cinco raízes externas — M=7

## Condições constantes utilizadas

As cadeias já impõem estritamente:
[
C1:145:quad hr-aq>0,
]
[
C2:245:quad h(r-p)-a(q-p)-(r-q)>0,
]
[
C3:345:quad h(r-1)-a(q-1)>0.
]
Defina
[
X=aq-hr,quad Y=ap-aq-hp+hr+q-r,quad Z=aq-a-hr+h.
]
As três condições dizem, respectivamente, (X<0,Y>0,Z<0).

## Comparações exatas

Com
[
L_2=rac{a(v-q)+h(r-v)}{r-q},
]
temos:
[
L_2-T_{147}=rac{(q-v)X}{q(q-r)},quad
L_2-T_{157}=rac{(r-v)X}{r(q-r)},
]
[
L_2-T_{247}=rac{(q-v)Y}{(p-q)(q-r)},quad
L_2-T_{257}=rac{(r-v)Y}{(p-r)(q-r)},
]
[
L_2-T_{357}=rac{(r-v)Z}{(q-r)(r-1)}.
]

Pela ordem (0<p<1<q<r<s<v), os fatores racionais que multiplicam (X) nas duas primeiras expressões são positivos; os fatores que multiplicam (Y) nas duas seguintes são negativos; o fator que multiplica (Z) na última é positivo. Como (X<0,Y>0,Z<0), as cinco diferenças são estritamente negativas:
[
oxed{L_2<T_{147},T_{157},T_{247},T_{257},T_{357}.}
]

## Consequência lógica

A cadeia exige (c>L_2). Como (L_2) está abaixo dessas cinco raízes, esse limite inferior, isoladamente, não força o sinal de nenhum dos cinco determinantes correspondentes. A comparação com (T_{137}=0) permanece não decidida por esta análise.

Esta rodada não elimina novas assinaturas e não altera o teto combinatório de 138. Ela fecha cinco comparações cruzadas do sistema de intervalos.

## Verificação

O verificador em M7/verificadores/verificar_L2_abaixo_raizes.py reconstrói as cinco diferenças em SymPy e confirma as identidades por cancelamento algébrico. A prova de sinal usa separadamente as três desigualdades estritas das cadeias e a ordem dos parâmetros.
