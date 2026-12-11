# M=8 — sistema correto de segunda ordem no ramo S5*=S6*=0

**Classificação:** expansão algébrica exata para os pares (4,6) e (5,7), com testemunha racional de compatibilidade dessas quatro condições de lado. Não é uma construção admissível global.

## 1. Parametrização

No esqueleto-limite
[
P_4^*=P_5^*=P_6^*=O,
]
suponha
[
P_k(epsilon)=epsilon(a,v)+epsilon^2 U_k+O(epsilon^3),
quad U_k=(X_k,Y_k),quad k=4,5,6.
]
A igualdade do primeiro coeficiente vetorial é a hipótese de que os dois segmentos que colapsam têm direção-limite vertical e comprimento de ordem epsilon. Para os segmentos externos, usamos os limites já fixados P_3^*=(2,2) e P_7^*=(1,-1).

Escreva
[
A=(X_5-X_4)-(Y_5-Y_4),quad
B=(X_6-X_4)-(Y_6-Y_4),
]
[
C=(X_6-X_5)+(Y_5-Y_6),quad
T=[U_5-U_4,U_6-U_4],
]
[
D=(X_4+Y_4)-(X_5+Y_5),quad
E=(X_4+Y_4)-(X_6+Y_6),quad
F=(X_5+Y_5)-(X_6+Y_6).
]

## 2. Condições dominantes

A expansão dos determinantes orientados dá, a menos de fatores positivos comuns:
- para o par (S4,S6), a primeira condição de lado é (AB<0);
- a segunda condição de lado é (CT<0);
- para o par (S5,S7), a primeira condição de lado é (TD<0);
- a segunda condição de lado é (EF<0).

O termo T é a área orientada do triângulo formado pelos três vetores U4,U5,U6. Ele aparece na ordem epsilon^4 no determinante [P4,P5,P6], porque os três vértices coincidem até primeira ordem. Não pode ser descartado nem substituído por uma diferença linear isolada.

## 3. Testemunha racional

A escolha
[
U_4=(-1,-5),quad U_5=(4,-2),quad U_6=(-2,1)
]
fornece
[
(A,B,C,T,D,E,F)=(2,-7,-9,33,-8,-5,3).
]
Logo
[
AB=-14<0,quad CT=-297<0,quad TD=-264<0,quad EF=-15<0.
]
Portanto, as quatro desigualdades dominantes são simultaneamente compatíveis. Isso refuta qualquer alegação de que esses dois pares, isoladamente, excluem todo o ramo de segunda ordem.

## 4. Limites da conclusão

A testemunha verifica apenas os quatro requisitos de lado correspondentes aos pares (4,6) e (5,7). Ainda faltam:
- os outros 17 pares não consecutivos;
- interioridade dos parâmetros de interseção;
- não concorrência de três ou mais segmentos;
- distinção dos 21 pontos de cruzamento;
- compatibilidade com todos os segmentos consecutivos e suas direções.

A próxima etapa é incorporar as desigualdades dos demais pares no mesmo sistema e testar sua viabilidade. Nenhuma conclusão sobre A8 é obtida aqui.
