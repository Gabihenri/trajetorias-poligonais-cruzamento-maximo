# M8 — limites dos parametros de cruzamento no nucleo S3,S4,S5,S6

## 1. Configuracao-limite ja estabelecida

No estrato completo, a analise anterior fornece:
[
P_2^*=P_4^*=P_6^*=O,
quad S_3^*=S_4^*=[O,A],
quad S_5^*=S_6^*=[O,B],
]
com (A=P_3^*\ne O), (B=P_5^*\ne O), e as direcoes de (OA) e (OB) distintas (45 graus e 90 graus no padrao escolhido).

Para cada (n), os tres pares nao consecutivos do nucleo:
[
(S_3^{(n)},S_5^{(n)}),\quad
(S_3^{(n)},S_6^{(n)}),\quad
(S_4^{(n)},S_6^{(n)})
]
cruzam propriamente.

## 2. Parametros afins e seus limites

Escreva os parametros de cruzamento:
[
P_2^{(n)}+s_{35}^{(n)}v_3^{(n)}
=P_4^{(n)}+t_{35}^{(n)}v_5^{(n)},
]
[
P_2^{(n)}+s_{36}^{(n)}v_3^{(n)}
=P_5^{(n)}+t_{36}^{(n)}v_6^{(n)},
]
[
P_3^{(n)}+s_{46}^{(n)}v_4^{(n)}
=P_5^{(n)}+t_{46}^{(n)}v_6^{(n)}.
]
A admissibilidade implica todos os seis parametros em ((0,1)).

Como os segmentos-limite se intersectam apenas em (O), e os vetores-limite sao nao paralelos em cada um desses pares, a unicidade da representacao afim no limite da:
[
oxed{
s_{35}^{(n)}\to0,\quad t_{35}^{(n)}\to0;
}
]
[
oxed{
s_{36}^{(n)}\to0,\quad t_{36}^{(n)}\to1;
}
]
[
oxed{
s_{46}^{(n)}\to1,\quad t_{46}^{(n)}\to1.
}
]
A prova e por compacidade: qualquer subsequencia dos parametros tem subsequencia convergente em ([0,1]); passando ao limite nas equacoes vetoriais, a intersecao unica dos segmentos-limite determina os parametros indicados. Logo todos os limites subsequenciais coincidem.

## 3. Interpretacao geometrica

Os tres cruzamentos proprios sao forçados a migrar para o mesmo ponto-limite (O), mas aproximam-se por cantos diferentes:
- (S_3\times S_5): extremidade inicial de ambos;
- (S_3\times S_6): inicial de (S_3), final de (S_6);
- (S_4\times S_6): extremidade final de ambos.

Portanto, a questao de primeira ordem nao e apenas se tres cruzamentos podem coalescer, mas se os tres podem faze-lo com essas tres combinacoes de extremidades simultaneamente.

## 4. Limite logico

Os limites dos parametros nao fornecem, por si, uma contradicao: parametros estritamente interiores podem convergir a 0 ou 1. Tambem nao determinam as taxas relativas, por exemplo:
[
s_{35}^{(n)},\ t_{35}^{(n)},s_{36}^{(n)}, 1-t_{36}^{(n)},1-s_{46}^{(n)}, 1-t_{46}^{(n)}.
]
Essas seis quantidades positivas podem tender a zero em ordens distintas.

## 5. Proximo passo

Introduzir coordenadas locais em torno de O e expandir as tres equacoes de intersecao. Comparar as seis distancias positivas as extremidades com as perturbacoes angulares dos quatro segmentos. A meta e obter uma identidade de sinais ou uma desigualdade incompatível; sem isso, o resultado permanece uma descricao assintotica necessaria, nao uma obstrucao.
