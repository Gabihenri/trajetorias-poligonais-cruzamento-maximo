# Testemunha racional: L1 < U4 e L2 > T137 — M=7

## Objetivo

Testar se a condição (L_2<T_{137}=0) é uma exigência universal ou apenas uma restrição para a assinatura que requer (c<T_{137}).

A testemunha abaixo satisfaz as cinco cadeias de cruzamento e tem (L_1<U_4), mas (L_2>0). Portanto, (L_2<T_{137}) não é uma condição universal do sistema: ela só é necessária quando a assinatura escolhida exige (c<T_{137}).

## Dados racionais

[
(p,q,r,s,v)=\left(\frac12,2,3,4,5\right),
quad
(a,b,h)=\left(\frac{53}{10},\frac{399}{50},\frac{18}{5}\right),
quad c=\frac{46}{5}.
]
Os sete pontos normalizados são
[
Q_i=(t_i,z_i),quad
t=(0,\tfrac12,1,2,3,4,5),
]
[
z=(0,1,0,\tfrac{18}{5},\tfrac{53}{10},\tfrac{399}{50},\tfrac{46}{5}).
]

## Limites das cinco cadeias

A avaliação exata fornece
[
L_1=-8,qquad L_2=\frac{87}{10}=8.7,
]
e
[
egin{aligned}
U_1&=\frac{399}{40}=9.975, &
U_2&=\frac{3491}{350}\approx9.974286,\
U_3&=\frac{266}{25}=10.64, &
U_4&=\frac{1017}{100}=10.17,\
U_5&=10, &
U_6&=\frac{72}{5}=14.4,\
U_7&=\frac{533}{50}=10.66.
end{aligned}
]
Assim,
[
\max(L_1,L_2)=\frac{87}{10}
<\frac{46}{5}
<\frac{399}{40}=\min_j U_j.
]
Logo (c) satisfaz simultaneamente todos os limites das cinco cadeias. Em particular,
[
L_1<U_4,qquad L_2>0=T_{137}.
]

## Determinantes e raízes externas

Os seis valores de (c) que anulam os determinantes externos são
[
T_{137}=0,quad T_{147}=9,quad T_{157}=\frac{53}{6},
quad T_{247}=\frac{44}{5},quad
T_{257}=\frac{437}{50},quad T_{357}=\frac{53}{5}.
]
Nenhum coincide com (c=46/5).

A avaliação exata dos 35 determinantes (E_{ijk}), para (1\le i<j<k\le7), confirma que todos são não nulos. O menor valor absoluto entre eles é (3/50). Portanto, não há três pontos colineares; em particular, não há concorrência tripla de retas-suporte.

## Conclusão

Esta é uma testemunha racional explícita de uma configuração que satisfaz as cinco cadeias de cruzamento e não está na fronteira de nenhum dos 35 determinantes. Ela mostra que
[
L_2<T_{137}=0
]
não deve ser imposto a todas as assinaturas. A desigualdade é exigida somente para a escolha de sinal de (E_{137}) correspondente a (c<T_{137}). Para a testemunha acima, (c>T_{137}).

Esta testemunha também demonstra que a condição (L_1<U_4) pode ser satisfeita simultaneamente com (L_2>0); portanto, as duas condições não são contraditórias nem uma implica a outra com sinal fixo. O exemplo deve ser usado como testemunha de viabilidade do sistema normalizado, não como argumento de que todas as assinaturas são viáveis.
