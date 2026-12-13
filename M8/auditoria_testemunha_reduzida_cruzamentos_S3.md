# M8 — auditoria da testemunha reduzida e teste dos cruzamentos com S3

## Objetivo

Verificar se a testemunha numérica registrada em `testemunha_numerica_viabilidade_sistema_reduzido.md` satisfaz também os cruzamentos obrigatórios entre (S_3) e os segmentos finais. O teste não deve ser confundido com uma prova de inexistência.

## Dados da testemunha

Foram usados:
[
q_3=7.678747, r_3=4.529397;\
q_4=1.441875, r_4=7.344804;\
q_5=0.210174, r_5=1.346482;\
q_6=4.697071, r_6=1.342450;\
q_7=0.662535, r_7=0.217253;\
q_8=0.988651, r_8=0.156919.
]
Com (s_j=q_jr_j), as fórmulas (H_j=(s_j-s_{j+1})/(r_j-r_{j+1})) para (j=3,ldots,7) reproduzem aproximadamente:
[
H_3=-8.59193870, H_4=1.71836286,\
H_5=-1493.69728573, H_6=5.47605908, H_7=-0.18564010.
]
A altura terminal (H_8=5.834497) é um extremo livre do último segmento, não requer um segmento (S_9).

Os seis valores (H_{jk}) reproduzem os números da testemunha e satisfazem as condições do sistema reduzido.

## Reconstrução de S3

Na coordenada escalada (H=y/\sin\delta), com (V=10), (P_2=(-V\cos\delta,V)). O vértice (P_3) é o ponto de (S_4) à altura (H_3):
[
x(P_3)=-s_4+H_3(r_4-\cos\delta).
]
A reta suporte de (S_3=P_2P_3) é então comparada com a reta (S_j):
[
x_j(H)=-s_j+H(r_j-\cos\delta).
]
Para os dados acima, a altura de interseção dos suportes (S_3,S_j), (j=5,6,7,8), é aproximadamente:
[
H_{35}=15.036214,\
H_{36}=12.715652,\
H_{37}=10.541444,\
H_{38}=10.371438.
]
Essas alturas excedem (V=10), que é a altura de (P_2). Portanto, nenhuma dessas interseções pertence ao segmento (S_3), cujo intervalo vertical é ((H_3,V)=(-8.591939,10)). A testemunha reduzida não é uma trajetória admissível completa.

O resultado é independente da escolha pequena de (\delta) testada, pois a expressão limite e os valores calculados variam apenas por arredondamento nos números apresentados.

## Conclusão

1. A testemunha confirma apenas a viabilidade do subsistema dos seis cruzamentos entre (S_4,ldots,S_8), com interioridade e sinais.
2. Ela falha nos cruzamentos obrigatórios (S_3\cap S_j), (j=5,ldots,8).
3. Isso não demonstra que o sistema completo seja inviável; demonstra que a busca precisa incorporar desde o início os cruzamentos com (S_3) e os demais pares não consecutivos.
4. Não se deve apresentar a testemunha reduzida como construção geométrica ou contraexemplo à impossibilidade de M8.

## Próximo passo

Adicionar explicitamente as condições (H_{3j}\in (H_3,V)\cap I_j), para (j=5,ldots,8), usando a reta (S_3=P_2P_3) determinada por (P_2) e (P_3\in S_4). Depois incorporar também os cruzamentos (S_1\cap S_3, S_1\cap S_j) e as restrições de extremos de todos os segmentos.
