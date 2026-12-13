# M8 — ajuste de V recupera os cruzamentos de S3 na testemunha reduzida

## Correção do teste anterior

A testemunha reduzida falhava para (V=10), pois as interseções de (S_3) com (S_5,ldots,S_8) ficavam além de (P_2). A fórmula (H_{3j}) depende de (V); portanto, embora mudar apenas (\delta) não resolva, variar (V) pode resolver esse defeito específico.

Mantendo os parâmetros (q_j,r_j) da testemunha reduzida e escolhendo (V=0.1), obtêm-se:
[
H_{35}\approx0.0792004,\quad
H_{36}\approx-0.7647865,\quad
H_{37}\approx0.0852069,\quad
H_{38}\approx0.0832432.
]
Como (H_3\approx-8.5919387), todas as alturas satisfazem (H_3<H_{3j}<V=0.1).

Elas também pertencem aos intervalos verticais dos segmentos finais:
[
I_5=(-1493.6973,1.71836),\
I_6=(-1493.6973,5.47606),\
I_7=(-0.185640,5.47606),\
I_8=(-0.185640,5.834497).
]
Logo, os quatro cruzamentos (S_3\cap S_j), (j=5,6,7,8), são recuperados no nível das condições de interseção de suportes e intervalos verticais.

## Limite do resultado

Isto ainda não constitui uma trajetória admissível M8. Não foram verificados todos os cruzamentos envolvendo (S_1,S_2), a compatibilidade completa das coordenadas dos extremos, nem a distinção entre todos os pontos de cruzamento e a ausência de concorrências múltiplas. O valor (V=0.1) é uma correção da falha específica com (S_3), não uma solução completa.

## Conclusão corrigida

- Alterar apenas (\delta) não corrige a falha, pois (H_{3j}) independe de (\delta).
- Alterar (V) altera (H_{3j}).
- Para os parâmetros reduzidos registrados, (V=0.1) satisfaz as quatro condições de cruzamento de (S_3) com (S_5,ldots,S_8).
- Portanto, a falha anterior para (V=10) não pode ser promovida a uma obstrução geral.

## Próximo passo

Manter (V) como variável livre e incorporar simultaneamente as condições de (S_1,S_2), em vez de fixar (V) prematuramente. Depois verificar todos os cruzamentos e pontos de interseção da trajetória completa.
