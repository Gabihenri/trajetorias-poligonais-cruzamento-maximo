# M8 — Caso B: ordem radial e limite do critério de cruzamento

## Coordenadas

Com P1 como origem, no Caso B os vetores u1 e u2 têm limites não nulos de sentidos opostos. Os pontos de interseção obrigatórios de Sj com S1 e S2 são:
[
X_{1j}=-\alpha_j u_1,\qquad X_{2j}=\beta_j u_2,
\quad 0<\alpha_j,\beta_j<1.
]
Defina as distâncias radiais positivas:
[
\rho_{1j}=\alpha_j\lVert u_1\rVert,\qquad
\rho_{2j}=\beta_j\lVert u_2\rVert.
]
No limite, os dois raios apontam para a mesma semirreta.

## Lema geométrico local

Para duas semirretas distintas com origem comum, se A,C estão na primeira semirreta e B,D na segunda, os segmentos AB e CD cruzam propriamente no interior de ambos se, e somente se, a ordem dos extremos nas duas semirretas é oposta:
[
(\rho_A-\rho_C)(\rho_B-\rho_D)<0.
]
A afirmação aplica-se aos trechos intermediários [X1j,X2j] e [X1k,X2k] quando os dois raios pertencem às semirretas consideradas e a abertura é não degenerada.

## Limitação lógica essencial

A admissibilidade original exige que os segmentos completos Sj e Sk se cruzem quando |j-k|≥2. Ela não exige que a interseção esteja nos subsegmentos [X1j,X2j] e [X1k,X2k]. Logo, não se pode concluir diretamente que:
[
(\rho_{1j}-\rho_{1k})(\rho_{2j}-\rho_{2k})<0
]
para todos os pares não consecutivos.

Essa desigualdade é uma condição necessária somente para os pares cujo cruzamento ocorre dentro dos dois trechos intermediários. Para obter uma obstrução global, será preciso:
1. provar que pelo menos certos cruzamentos obrigatórios ocorrem nesses trechos; ou
2. analisar separadamente as regiões externas e mostrar que nelas também há incompatibilidade com os cruzamentos exigidos.

## Próxima investigação

Usar a estrutura da cadeia S4,...,S8 e as interseções com S1,S2 para localizar os cruzamentos entre pares não consecutivos. A meta é identificar um subconjunto de pares para os quais a interseção necessariamente cai nos trechos intermediários. Não promover o critério local a uma conclusão global sem essa demonstração.

## Classificação

Lema geométrico local válido. Aplicabilidade global ainda não demonstrada. Caso B permanece aberto.
