# M8 — lema da semirreta para o ultimo segmento

## Enunciado

Seja (P_7) o inicio do ultimo segmento e fixe uma direcao (w\ne0). Considere a semirreta
[
\mathcal R=P_7+\tau w,\qquad \tau>0.
]
Suponha que, para cada (i=1,\ldots,6), a semirreta intersecte o interior relativo de (S_i=[P_{i-1},P_i]) transversalmente, no ponto
[
X_i=P_7+\tau_iw,\qquad \tau_i>0.
]
Seja
[
r_* = \max_{1\le i\le6}\tau_i.
]
Entao, para qualquer (r>r_*), o segmento
[
S_8=[P_7,P_7+rw]
]
cruza propriamente cada um dos segmentos (S_1,\ldots,S_6).

## Prova

Para cada i, por hipotese (X_i\in\operatorname{relint}(S_i)), e (X_i=P_7+\tau_iw) com (0<\tau_i\le r_*<r). Logo (X_i\in\operatorname{relint}(S_8)). A transversalidade entre a reta suporte de (S_i) e a direcao w garante que o cruzamento e proprio. Portanto todos os seis cruzamentos ocorrem no interior dos dois segmentos.

Se a trajetoria (P_0,\ldots,P_7) ja e admissivel, os seis pontos (X_i) sao distintos: se (X_i=X_j), esse ponto pertenceria a tres segmentos distintos (S_i,S_j,S_8), salvo quando i,j sao consecutivos; nesse caso pertenceria ao ponto comum dos segmentos consecutivos, que e um extremo de ambos e contradiz (X_i\in\operatorname{relint}(S_i)\cap\operatorname{relint}(S_j)). Assim a condicao de ausencia de concorrencia tripla tambem e preservada.

## Consequencia para a analise de r

Uma vez fixados (P_7) e a direcao (w), as condicoes de cruzamento de (S_8) com os seis segmentos anteriores sao:
1. a semirreta a partir de (P_7) na direcao w deve atravessar o interior de cada (S_i);
2. o comprimento r deve exceder os seis parametros positivos de encontro.

Portanto, todas as condicoes de cruzamento de S8 quanto ao comprimento sao cotas inferiores (r>\tau_i). Nao ha cota superior geometrica gerada por esses cruzamentos. Em particular, comparar apenas as cotas inferiores (r_{18}) e (r_{48}) nao pode produzir contradicao: se as respectivas condicoes de semirreta forem satisfeitas, aumentar r satisfaz ambas.

## Aplicacao ao M8

Para o ramo atual, (w=(1,-k)) e (P_7) e determinado por (v_1,\ldots,v_7). As condicoes (1,8), (2,8), (3,8), (4,8), (5,8), (6,8) devem ser reinterpretadas como seis testes de incidencia da mesma semirreta com (S_1,\ldots,S_6), seguidos da escolha de r maior que todos os parametros de encontro.

A reducao nao resolve a existencia da direcao w: ela transfere a dificuldade para a intersecao de seis cones angulares/intervalos de direcoes vistos de P7. Essa intersecao e o objeto geometrico natural para a proxima etapa.

## Limites

O lema pressupoe que a trajetoria ate S7 ja satisfaz a admissibilidade relevante, que os encontros da semirreta com S1,...,S6 sao interiores e transversais, e que a semirreta nao passa por intersecoes preexistentes entre segmentos. A ultima condicao e necessaria para evitar concorrencia tripla com S8.
