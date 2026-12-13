# M8 — Caso B: primeiro teste de extensão para S7 e S8

## 1. Objetivo e coordenadas

Partimos da família local já construída, com (t>0):
[
P_2=(0,0),quad P_3=(1,0),quad
P_4=(1/2,-t),
]
[
P_5=(1/2,1-t),quad
P_6=(1/2+t,-2t).
]
Ela garante os cruzamentos 35, 36 e 46 e converge ao retorno central.

As direções-limite requeridas para (S_7,S_8) são ambas (3\pi/4) módulo (pi). O teste adicional é:
- (S_7) deve cruzar (S_3,S_4,S_5);
- (S_8) deve cruzar (S_3,S_4,S_5,S_6).

## 2. Condição de lado para S7

Como (S_7=P_6P_7) deve cruzar (S_3=P_2P_3), e (P_6) está abaixo da reta suporte de (S_3) nesta família, (P_7) deve estar acima dela. Se a direção de (S_7) converge à direção de inclinação negativa, o deslocamento horizontal de (P_6) para (P_7) é negativo. Assim, no regime desta família, (P_7) desloca-se para a esquerda de (P_6).

Isso explica a dificuldade observada para (S_8): sua direção também deve tender à inclinação negativa, enquanto (S_8) precisa cruzar (S_6), que nesta família permanece próximo da faixa vertical (x=1/2).

A observação é específica à família escolhida. Não é ainda um lema para toda sequência quase ótima: a inclinação e a posição horizontal de (S_6) podem variar em escalas assintóticas independentes.

## 3. Experimento numérico exploratório

Foi feita busca aleatória sobre comprimentos positivos e direções de (S_7) próximas de (3\pi/4), verificando interseção própria com (S_3,S_4,S_5). Encontraram-se escolhas que satisfazem simultaneamente esses três cruzamentos.

Fixada uma dessas escolhas, uma busca aleatória adicional por (S_8), com direção próxima à de (S_7), não encontrou segmento que cruzasse simultaneamente (S_3,S_4,S_5,S_6).

**Classificação:** evidência computacional exploratória, não prova de impossibilidade. A busca aleatória não cobre todas as escalas, nem todas as posições de (P_7), nem perturbações coordenadas dos vetores anteriores.

## 4. Próximo passo matemático

Não devemos tentar concluir a impossibilidade a partir dessa busca. O próximo passo é obter condições determinantes exatas para:
[
S_7\times S_3,quad S_7\times S_4,quad S_7\times S_5,
]
[
S_8\times S_3,quad S_8\times S_4,quad
S_8\times S_5,quad S_8\times S_6.
]
Depois, comparar os intervalos dos parâmetros de interseção ao longo de (S_7,S_8). A possível contradição deve surgir de uma incompatibilidade de ordem/posição, não apenas do sinal da componente horizontal.

## 5. Conclusão

A extensão para (S_7,S_8) é o primeiro ponto em que a família local enfrenta uma dificuldade global concreta. Ainda não há prova de que o Caso B seja impossível, nem construção completa que aproxime (sqrt2/2) para M8.
