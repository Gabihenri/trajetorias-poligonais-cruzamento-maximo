# M8 — redução linear em V das condições de cruzamento S3-Sj

## 1. Observação estrutural

Fixados os parâmetros (q_k,r_k) (e portanto (s_k=q_kr_k) e as alturas (H_3,\ldots,H_8)), as alturas dos vértices compartilhados não dependem de (V). Para (j=5,6,7,8), a interseção do suporte de (S_3) com o suporte de (S_j) é
[
H_{3j}=\frac{N_j(V)}{D_j(V)},
]
onde
[
N_j(V)=V(H_3r_4-s_4+s_j)-H_3s_j,
]
[
D_j(V)=Vr_j+H_3(r_4-r_j)-s_4.
]

Logo, numerador e denominador são afins em (V).

## 2. Teste de intervalo como desigualdades afins

Se (I_j=(L_j,U_j)), com (L_j<U_j), o cruzamento próprio exige:
[
D_j(V)<0,
quad
N_j(V)-L_jD_j(V)<0,
quad
N_j(V)-U_jD_j(V)>0.
]
As duas últimas expressões são afins:
[
F_{j,T}(V):=N_j(V)-TD_j(V)=A_{j,T}V+B_{j,T},
]
com
[
A_{j,T}=H_3r_4-s_4+s_j-Tr_j,
]
[
B_{j,T}=-H_3s_j-T[H_3(r_4-r_j)-s_4].
]
Para cada segmento:
- (j=5): (L_5=H_5, U_5=H_4);
- (j=6): (L_6=H_5, U_6=H_6);
- (j=7): (L_7=H_7, U_7=H_6);
- (j=8): (L_8=H_7, U_8=H_8).

Assim, uma vez fixados (q,r), todas as condições de cruzamento de (S_3) com (S_5,\ldots,S_8) são um conjunto finito de desigualdades lineares estritas em (V).

## 3. Interseção dos intervalos admissíveis

Cada desigualdade (aV+b<0) ou (aV+b>0) fornece:
- um limite inferior ou superior para (V), se (a\ne0), respeitando o sinal de (a);
- uma condição apenas sobre (b), se (a=0).

Deve-se intersectar todos esses limites com:
[
V>\max(q_4,q_5,q_6,q_7,q_8)
]
e com (D_j(V)<0) para cada (j). Como (r_j>0), cada (D_j<0) também fornece um limite superior para (V).

O teste exato para os parâmetros fixos é, portanto, a não vacuidade da interseção de intervalos abertos resultante. Não é necessário fazer uma busca numérica em (V).

## 4. O que esta redução resolve — e o que não resolve

Resolve exatamente a eliminação de (V) do subsistema formado por:
- interioridade de (Y_4,\ldots,Y_8) em (S_2);
- cruzamentos próprios (S_3\cap S_j), para (j=5,6,7,8).

Ainda precisam ser incorporados os cruzamentos com (S_1,S_2), os seis cruzamentos entre segmentos finais, a distinção de todos os pontos de cruzamento e a ausência de concorrências triplas. A não vacuidade deste intervalo é necessária, mas não suficiente para uma trajetória M8 admissível.
