# Limites de magnitude dos determinantes consecutivos — padrão {1,3,5}, M6

**Data:** 11/12/2026  
**Classificação:** consequência algébrica exata das condições de cruzamento; não é uma contradição assintótica.

## 1. Notação

Mantemos P5=(0,0), S5=P4P5 e S6 horizontal. Para vetores U,V, escreva [U,V]=det(U,V), e defina
[
h_j=[P_j,P_4]quad(j=0,1,2,3,4),qquad q_i=[P_{i-1},P_i]quad(i=1,2,3).
]
Temos h4=0. Pelos cruzamentos S_i∩S5, já sabemos que h_{i-1}h_i<0 para i=1,2,3.

## 2. Identidade para o primeiro determinante do critério

Para A=P_{i-1}, B=P_i e C=P4,
[
D(A,B,C)=det(B-A,C-A).
]
Expandindo bilinearmente,
[
D(A,B,C)=[B-A,P4-A]
=[A,B]+[A,P4]-[B,P4]
=q_i+h_{i-1}-h_i.
]
Além disso,
[
D(A,B,P5)=D(A,B,0)=[A,B]=q_i.
]
A primeira desigualdade do critério de cruzamento próprio é, portanto,
[
q_i(q_i+h_{i-1}-h_i)<0. 	ag{*}
]

## 3. Lema de sinal e magnitude

Sejam x e d números reais com xd<0. Então x(x+d)<0 se, e somente se, x e d têm sinais opostos e |x|<|d|. Aplicando com x=q_i e d=h_{i-1}-h_i, obtemos de (*):

[
oxed{
operatorname{sgn}(q_i)=-operatorname{sgn}(h_{i-1}-h_i),qquad
0<|q_i|<|h_{i-1}-h_i|.
}
]

Como h_{i-1} e h_i têm sinais opostos, h_{i-1}-h_i tem o mesmo sinal de h_{i-1}. Logo

[
oxed{
operatorname{sgn}(q_i)=-operatorname{sgn}(h_{i-1}),qquad
0<|q_i|<|h_{i-1}|+|h_i|.
}
]

Em particular, q1,q2,q3 alternam de sinal. Mais explicitamente, se h0 tem sinal σ, então
[
operatorname{sgn}(h_0,h_1,h_2,h_3)=(sigma,-sigma,sigma,-sigma)
]
e
[
operatorname{sgn}(q_1,q_2,q_3)=(-sigma,sigma,-sigma).
]

## 4. Interpretação e limites

Os q_i são áreas orientadas duplas dos triângulos P5P_{i-1}P_i. A condição mostra que cada triângulo tem orientação oposta à posição de P_{i-1} em relação à reta P4P5, e que sua área orientada é estritamente menor que a soma dos módulos dos dois determinantes h adjacentes.

Essa conclusão não fornece, por si só, uma cota uniforme após normalização: os h_j também podem tender a zero em taxas distintas. Tampouco se pode somar as desigualdades como se os termos h_j fossem independentes; os pontos compartilham vértices e satisfazem outras condições de cruzamento.

## 5. Próximo passo

Combinar a alternância de q_i com a alternância dos y_j em relação a S6 e com as condições de cruzamento entre (S1,S3), (S1,S4) e (S2,S4). O objetivo é obter uma incompatibilidade de sinais ou uma desigualdade cíclica, sem pressupor ordem dos interceptos em S5/S6.

**Conclusão:** os três determinantes consecutivos q1,q2,q3 têm sinais alternados e satisfazem limites estritos de magnitude. É um refinamento exato do sistema determinantal, não uma prova de que o padrão limite é impossível. A6 permanece em aberto.
