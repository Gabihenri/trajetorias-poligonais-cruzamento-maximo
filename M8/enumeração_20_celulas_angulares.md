# M8 — enumeração das 20 células angulares compatíveis

## 1. Relações angulares disponíveis

Neste ramo da investigação, as relações de ordem registradas são:
[
r_4>r_5,\qquad r_6>r_7,\qquad r_6>r_8.
]
Não se deve acrescentar uma comparação entre (r_4) e (r_6), nem entre (r_7) e (r_8), sem uma demonstração independente.

Assumimos nesta enumeração que os cinco valores (r_4,\ldots,r_8) são dois a dois distintos. Os casos de igualdade ficam fora das células abertas e devem ser tratados separadamente como casos de suportes paralelos/coincidentes.

## 2. Contagem exata

As ordens totais decrescentes compatíveis com as três relações acima são as extensões lineares do poset dado por (4\succ5), (6\succ7), (6\succ8).

Há exatamente:
[
\boxed{20}
]
ordens totais.

Uma maneira de verificar a contagem: entre as (5!=120) permutações, cada par de restrições independentes (4\succ5), (6\succ7), (6\succ8) tem probabilidade (1/2) de ocorrer, e as três envolvem blocos disjuntos. Logo:
[
120\left(\frac12\right)^3=15.
]
**Correção:** essa conta de independência não é válida porque as restrições (6\succ7) e (6\succ8) compartilham o elemento 6. A contagem correta é 20, obtida por enumeração das extensões lineares ou pelo seguinte argumento: escolher a posição relativa de 4 e 5 exige 4 antes de 5; entre as outras três posições, 6 deve preceder 7 e 8. Das (5!) ordens, o número que satisfaz (4\succ5) é (60); para cada uma das posições relativas de 6,7,8, a condição de 6 ser o primeiro desses três ocorre em (1/3) das ordens. Assim, (60/3=20).

## 3. As 20 ordens

As listas abaixo estão em ordem decrescente de (r):

1. (4>5>6>7>8)
2. (4>5>6>8>7)
3. (4>6>5>7>8)
4. (4>6>5>8>7)
5. (4>6>7>5>8)
6. (4>6>7>8>5)
7. (4>6>8>5>7)
8. (4>6>8>7>5)
9. (6>4>5>7>8)
10. (6>4>5>8>7)
11. (6>4>7>5>8)
12. (6>4>7>8>5)
13. (6>4>8>5>7)
14. (6>4>8>7>5)
15. (6>7>4>5>8)
16. (6>7>4>8>5)
17. (6>7>8>4>5)
18. (6>8>4>5>7)
19. (6>8>4>7>5)
20. (6>8>7>4>5)

## 4. Uso na matriz linear

Cada uma dessas 20 ordens determina o sinal de todas as diferenças:
- quatro diferenças adjacentes (Gamma_m=r_m-r_{m+1}), (m=4,5,6,7);
- seis diferenças dos pares de cruzamento (Delta_{jk}=r_j-r_k), para ((j,k)=(4,6),(4,7),(4,8),(5,7),(5,8),(6,8)).

Assim, para cada ordem, a conversão das 24 comparações em desigualdades lineares fica unívoca. Isso elimina a necessidade de enumerar (2^{10}) vetores de sinais independentes.

## 5. Limitações e próximos casos

A redução para 20 células cobre somente o domínio em que os cinco (r_j) são distintos e as três relações angulares acima valem. Ainda é necessário:
1. tratar separadamente as paredes (r_j=r_k);
2. enumerar os ramos de sinais para distinção dos (q_j) e dos (s_j=q_jr_j);
3. incluir as condições de (S_3), (V) e a ausência de concorrências triplas;
4. obter certificados exatos ou testemunhas completas por célula.

A contagem de 20 é combinatória e exata; não constitui, por si, eliminação de nenhuma célula.
