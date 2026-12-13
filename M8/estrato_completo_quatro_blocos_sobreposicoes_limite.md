# M8 — estrutura dos quatro blocos de segmentos no limite angular

## 1. Quatro retas-suporte ligadas pela cadeia

Suponha primeiro o estrato completo (I_+=\{1,\ldots,8\}). No limite angular candidato, os pares (S_1,S_2), (S_3,S_4), (S_5,S_6), (S_7,S_8) sao, respectivamente, paralelos e compartilham um vertice. Como os dois segmentos de cada par sao nao degenerados, cada par pertence a uma mesma reta:
[
L_H,\quad L_Q,\quad L_K,\quad L_R.
]
A cadeia conecta essas retas por:
[
P_2^*=L_H\cap L_Q,\quad
P_4^*=L_Q\cap L_K,\quad
P_6^*=L_K\cap L_R.
]
As direcoes dos quatro suportes sao distintas, logo essas intersecoes consecutivas sao unicas.

## 2. Intersecoes entre suportes nao consecutivos

Defina:
[
X_{HK}=L_H\cap L_K,\quad
X_{HR}=L_H\cap L_R,\quad
X_{QR}=L_Q\cap L_R.
]
Esses pontos tambem sao unicos, pois os respectivos pares de direcoes nao sao paralelos.

No estrato completo, todos os pares entre os blocos 1 e 3 sao nao consecutivos. Logo os quatro cruzamentos originais:
[
S_1\cap S_5,\ S_1\cap S_6,\
S_2\cap S_5,\ S_2\cap S_6
]
convergem, cada um, para a intersecao unica (X_{HK}). Portanto:
[
X_{HK}\in S_1^*\cap S_2^*\cap S_5^*\cap S_6^*.
]
Analogamente, os quatro pares entre os blocos 1 e 4 forcam:
[
X_{HR}\in S_1^*\cap S_2^*\cap S_7^*\cap S_8^*,
]
e os quatro pares entre os blocos 2 e 4 forcam:
[
X_{QR}\in S_3^*\cap S_4^*\cap S_7^*\cap S_8^*.
]
Essas sao inclusoes em segmentos fechados, nao cruzamentos proprios no limite.

## 3. Consequencia intervalar forte

Se (J_1,J_2\subset L_H) sao os intervalos dos segmentos (S_1^*,S_2^*), entao:
[
x_H(X_{HK}),x_H(X_{HR})\in J_1\cap J_2.
]
Assim, a intersecao (J_1\cap J_2) contem os dois pontos (X_{HK}) e (X_{HR}). Se esses pontos sao distintos, a intersecao dos intervalos tem comprimento positivo.

Do mesmo modo:
[
x_Q(X_{QR}),x_Q(P_2^*)\in J_3\cap J_4
]
sempre que a incidencia com os blocos adjacentes tambem e usada; e
[
x_K(X_{HK}),x_K(P_6^*)\in J_5\cap J_6
]
sob as incidencias adjacentes correspondentes. Para evitar sobreafirmacao, as duas ultimas inclusoes precisam ser lidas apenas quando os pares de segmentos especificos estao entre os 21 pares obrigatorios; a conclusao incondicional deste arquivo e a primeira inclusao, derivada dos quatro pares entre blocos 1 e 3, e as inclusoes analogas dos pares de blocos 1/4 e 2/4.

## 4. Verificacao das incidencias entre blocos adjacentes

Para os blocos 1 e 2, os pares obrigatorios sao:
[
(1,3),\ (1,4),\ (2,4),
]
enquanto (2,3) e consecutivo e nao e exigido. Todos os tres pares tem a mesma intersecao de suportes (P_2^*). Portanto:
[
P_2^*\in S_1^*\cap S_2^*\cap S_3^*\cap S_4^*.
]
Para os blocos 2 e 3, os pares obrigatorios sao (3,5),(3,6),(4,6), o que da:
[
P_4^*\in S_3^*\cap S_4^*\cap S_5^*\cap S_6^*.
]
Para os blocos 3 e 4, os pares obrigatorios sao (5,7),(5,8),(6,8), dando:
[
P_6^*\in S_5^*\cap S_6^*\cap S_7^*\cap S_8^*.
]

## 5. Resultado global no estrato completo

Combinando as incidencias, obtemos:
[
egin{aligned}
J_1\cap J_2&\text{ contem }P_2^*,X_{HK},X_{HR},\\
J_3\cap J_4&\text{ contem }P_2^*,P_4^*,X_{QR},\\
J_5\cap J_6&\text{ contem }P_4^*,P_6^*,X_{HK},\\
J_7\cap J_8&\text{ contem }P_6^*,X_{HR},X_{QR}.
end{aligned}
]
Cada inclusao segue das familias de pares nao consecutivos listadas acima. Consequentemente, os dois segmentos de cada bloco tem intervalos-limite com intersecao nao vazia; em geral, contem varios pontos.

Isso mostra que o limite completo exige sobreposicoes colineares entre os dois segmentos de cada bloco. Tal sobreposicao e permitida no limite degenerado, embora proibida em cada trajetoria admissivel da sequencia.

## 6. Limite logico e proximo passo

A estrutura acima e uma condicao necessaria para o estrato (I_+=\{1,\ldots,8\}). Nao elimina esse estrato: segmentos consecutivos podem ter intervalos sobrepostos no limite sem que os segmentos da sequencia se sobreponham.

O proximo passo e escrever as seis intersecoes entre as quatro retas-suporte em coordenadas e verificar se os pontos forçados podem ter a ordem necessaria nos quatro intervalos. Em seguida, deve-se estudar a perturbacao de primeira ordem que separa as sobreposicoes colineares do limite.
