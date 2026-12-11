# Interioridade geométrica das 63 testemunhas racionais — M=7

## 1. Dualidade ponto-reta

A cada ponto dual Q_i=(t_i,z_i) associamos a reta primal L_i: y=t_i x-z_i. Como 0=t_1<t_2=p<t_3=1<t_4=q<t_5=r<t_6=s<t_7=v, as sete retas têm inclinações distintas e cada par se intersecta em um único ponto finito.

A abscissa da interseção L_i∩L_j é x_ij=(z_i-z_j)/(t_i-t_j). Para i=2,...,6, o segmento da trajetória situado sobre L_i tem como extremos L_{i-1}∩L_i e L_i∩L_{i+1}. Portanto, o cruzamento com L_j, |i-j|≥2, pertence estritamente ao segmento se e somente se min(x_i,i-1,x_i,i+1)<x_ij<max(x_i,i-1,x_i,i+1).

Há quatro índices j não adjacentes para cada um dos cinco índices internos i, totalizando exatamente 20 condições estritas por testemunha. Além disso, nas retas extremas \\(L_1\\) e \\(L_7\\), os cinco cruzamentos requeridos em cada uma devem ficar no mesmo semieixo a partir do vértice prescrito; são dez condições adicionais por testemunha.

## 2. Verificação racional das 63 testemunhas

Foi feita avaliação exata, com frações racionais, das 20 condições para cada uma das 63 linhas do CSV 63_assinaturas_racionais.csv.

Resultado: 63 testemunhas; 20 condições nos segmentos internos e 10 condições de semieixo nas retas extremas por testemunha. Foram verificadas exatamente 1.260 condições internas e 630 condições extremas, sem falhas. A avaliação foi feita sem arredondamento, com fractions.Fraction.

O verificador reprodutível está em verificadores/verificar_interioridade_63.py e usa fractions.Fraction. A versão ampliada testa também que todos os cruzamentos requeridos em \\(L_1\\) estão no mesmo semieixo a partir de \\(L_1\\cap L_2\\), e que todos os cruzamentos em \\(L_7\\) estão no mesmo semieixo a partir de \\(L_7\\cap L_6\\).

## 3. Por que isso basta para os 15 pares não consecutivos

Existem 15 pares (i,j) com 1≤i<j≤7 e j-i≥2. Se 2≤i,j≤6, as condições verificam o cruzamento dentro dos dois segmentos internos. Se i=1 ou j=7, a condição verifica o cruzamento dentro do segmento interno correspondente. O extremo livre de L_1 ou L_7 pode ser escolhido além de todos os cruzamentos finitos requeridos nessa reta. Como há apenas um número finito de cruzamentos, é sempre possível escolher esses dois extremos livres suficientemente distantes, sem alterar os cinco segmentos internos.

Assim, cada testemunha produz uma trajetória de sete segmentos em que todos os 15 pares não consecutivos se cruzam propriamente dentro dos segmentos.

## 4. Não degeneração e ausência de concorrência tripla

As inclinações t_i são distintas, logo nenhuma dupla de retas é paralela. Os 35 determinantes E_ijk foram conferidos não nulos para cada testemunha. Portanto, não há três retas concorrentes. Em particular, os vértices consecutivos são distintos, cada segmento interno tem comprimento positivo, e não há concorrência tripla.

## 5. Conclusão e limite lógico

As 63 testemunhas racionais não são apenas soluções do sistema de sinais: cada uma é geometricamente realizável como trajetória admissível com sete segmentos, sob a dualidade e a normalização descritas. A condição dos extremos foi conferida diretamente nas 63 linhas: todas as cinco interseções requeridas em cada reta extrema ficam estritamente no mesmo semieixo, permitindo escolher simultaneamente os dois extremos livres. Isso demonstra existência de pelo menos uma trajetória para cada uma das 63 assinaturas distintas.

Não demonstra ainda que as 63 assinaturas esgotem todas as configurações globais, nem que correspondam a 63 componentes conexas do espaço de trajetórias. A cobertura de todas as classes de ordem e a análise de componentes permanecem como problemas separados.
