# M8 — auditoria: restrições de S1 e S2 invalidam o ajuste V=0.1

## Correção necessária

A análise anterior variou (V) para fazer as interseções (S_3\cap S_j) entrarem no intervalo vertical de (S_3). Porém, os pontos (Y_j=S_j\cap S_2) também precisam estar no interior de (S_2). Na parametrização:
[
P_2=(-Vc,V),\qquad Y_j=(-q_jc,q_j),
]
portanto é obrigatório:
[
0<q_j<V\quad (j=4,5,6,7,8).
]
Em particular,
[
V>\max(q_4,q_5,q_6,q_7,q_8).
]

Analogamente, (X_j=S_j\cap S_1=(-s_j,0)) deve estar no interior de (S_1), cujo extremo esquerdo é (P_0=(-U,0)). Logo:
[
0<s_j<U\quad (j=4,5,6,7,8),
qquad U>\max_j s_j.
]

## Aplicação à testemunha reduzida

Para os parâmetros registrados:
[
(q_4,q_5,q_6,q_7,q_8)
=(1.441875,0.210174,4.697071,0.662535,0.988651),
]
e
[
(s_4,s_5,s_6,s_7,s_8)
\approx
(10.590289,0.282996,6.305583,0.143938,0.155138).
]
Assim, a geometria exige:
[
\boxed{V>4.697071,\qquad U>10.590289.}
]
A escolha anterior (V=0.1), embora coloque os quatro valores calculados (H_{3j}) dentro de ((H_3,V)), viola (q_6<V) e, portanto, não coloca (Y_6) no interior de (S_2). Não é uma configuração geométrica válida.

Para (V=10), a condição de interioridade dos pontos (Y_j) é satisfeita, mas as interseções (S_3\cap S_j) calculadas anteriormente ficam além de (P_2). Logo, nenhum dos dois valores testados fornece uma testemunha completa.

## Estado lógico corrigido

- O teste (V=0.1) não recupera os cruzamentos de (S_3) numa trajetória admissível, pois destrói os cruzamentos de (S_2) com os segmentos finais.
- O teste (V=10) respeita (q_j<V), mas falha nas interseções de (S_3).
- Isso não prova que todos os (V>\max q_j) falhem. É necessário testar as desigualdades de (H_{3j}) conjuntamente com (V>\max q_j), mantendo também (U>\max s_j).
- O sistema completo precisa impor desde o início as posições (X_j\in\operatorname{int}(S_1)) e (Y_j\in\operatorname{int}(S_2)).

## Próximo passo

Para os parâmetros fixos desta testemunha reduzida, estudar exatamente em (V) as condições
[
H_3<H_{3j}<V,\qquad q_j<V
quad(j=5,6,7,8),
]
separando polos e zeros dos denominadores. Em paralelo, manter (U>\max s_j). Se o conjunto de (V) for vazio, isso descarta somente esta testemunha reduzida, não o ramo geométrico geral.
