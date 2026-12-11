# Cota superior universal para A_M

## Teorema

Para todo M >= 2 para o qual a classe admissível seja não vazia,

A_M <= sin(pi/ceil(M/2)).

## Demonstração

Considere os segmentos de índices ímpares S_1,S_3,S_5,... . Seu número é n=ceil(M/2). Quaisquer dois desses segmentos são não consecutivos; logo, pela admissibilidade, cruzam-se propriamente. Em particular, suas direções módulo pi são distintas.

As direções módulo pi são pontos distintos do círculo projetivo, de comprimento angular total pi. Ordenando-as ciclicamente, os n gaps angulares positivos somam pi. Portanto, pelo menos um gap é <= pi/n.

O funcional a(P) é o mínimo de |sin(theta_i-theta_j)| sobre todos os pares não consecutivos. Em particular, é no máximo o seno do menor gap entre as direções ímpares. Como esse gap pertence a (0,pi/n] e pi/n <= pi/2 para n>=2, segue que a(P)<=sin(pi/n). Para n=1, a cota trivial a(P)<=1 coincide com sin(pi/2)=1.

Tomando o supremo sobre todas as trajetórias admissíveis, conclui-se A_M<=sin(pi/ceil(M/2)).

## Consequências

- M=4: A_4<=1.
- M=5 e M=6: A_M<=sqrt(3)/2.
- M=7 e M=8: A_M<=sqrt(2)/2.
- M=9 e M=10: A_M<=sin(pi/5)=(sqrt(10-2sqrt(5)))/4.

Os casos M=4,...,8 têm construções/argumentos específicos registrados em seus diretórios. Para M>=9, esta é apenas uma cota superior; não se afirma que seja atingível ou ótima.

## Monotonicidade

A truncagem de uma trajetória admissível de M+1 segmentos, removendo o último segmento, produz uma trajetória admissível de M segmentos. Os cruzamentos exigidos entre os segmentos restantes permanecem; pontos distintos e ausência de concorrências triplas também são preservados. O funcional da trajetória truncada é o mínimo sobre um subconjunto dos pares considerados antes, logo não diminui. Assim, a_M(truncada)>=a_{M+1}(original), e, tomando supremos, A_M>=A_{M+1}.

Portanto, a sequência (A_M) é não crescente, sempre que os respectivos conjuntos admissíveis sejam não vazios.

## Limite assintótico superior

Como ceil(M/2) tende a infinito,

limsup_{M->infinito} A_M <= lim_{M->infinito} sin(pi/ceil(M/2)) = 0.

Esta conclusão é uma cota superior assintótica, não uma estimativa inferior nem uma fórmula exata para A_M.
