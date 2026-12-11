# Investigação angular de M=13 — estrutura de igualdade da cota

## Cota superior

Para M=13, há sete segmentos de índice ímpar. A cota geral por empacotamento projetivo fornece
\[
A_{13}\leq\sin(\pi/7)\approx0.4338837391.
\]

## Rigidez necessária se a cota for atingida

Suponha que uma trajetória admissível satisfaça
\[
a(P)=\sin(\pi/7).
\]
As sete direções não orientadas de
\[
S_1,S_3,S_5,S_7,S_9,S_{11},S_{13}
\]
são pontos no círculo projetivo de comprimento \(\pi\). Toda distância angular projetiva entre dois desses pontos deve ser pelo menos \(\pi/7\), pois esses segmentos são dois a dois não consecutivos e seus pares entram no mínimo de \(a(P)\).

Ordenando os sete pontos, os sete gaps somam \(\pi\), cada um é pelo menos \(\pi/7\), logo todos são exatamente \(\pi/7\). Portanto, necessariamente, as direções ímpares formam um heptágono regular no círculo projetivo:
\[
\theta_{2k+1}\equiv\theta_1+k\pi/7\pmod\pi,
\qquad k=0,\ldots,6,
\]
após uma escolha de orientação cíclica.

## Restrições sobre as direções pares

Cada segmento par \(S_{2k}\) é consecutivo apenas aos dois segmentos ímpares vizinhos \(S_{2k-1}\) e \(S_{2k+1}\). Ele precisa, portanto, manter separação projetiva de pelo menos \(\pi/7\) em relação aos outros cinco segmentos ímpares.

Em particular, sua direção deve pertencer à região angular permitida pelo par de direções ímpares adjacentes que não são comparadas com ele. Além disso, os seis segmentos pares são dois a dois não consecutivos, de modo que suas próprias direções também devem ter separação projetiva de pelo menos \(\pi/7\).

Essas condições angulares formam um problema auxiliar de viabilidade. Não basta escolher cada direção par independentemente: as seis escolhas precisam satisfazer simultaneamente as restrições par-par.

## Obstáculo geométrico ainda não resolvido

Mesmo uma sequência de 13 direções que satisfaça todas as desigualdades angulares não determina uma trajetória admissível. É necessário escolher offsets das 13 retas-suporte e demonstrar que:
1. as interseções de retas consecutivas definem os vértices da trajetória;
2. cada segmento finito contém, em seu interior, as interseções com todas as retas não consecutivas;
3. os 66 cruzamentos são próprios e distintos;
4. não há concorrência de três retas-suporte relevantes;
5. os segmentos não são degenerados e não há sobreposição colinear.

O caso M12 mostra que a igualdade angular pode forçar uma obstrução de atingibilidade. Portanto, para M13, não se deve inferir atingibilidade apenas da existência de uma configuração de direções.

## Classificação atual

- **Teorema:** \(A_{13}\leq\sin(\pi/7)\).
- **Condição necessária para igualdade:** as sete direções ímpares são igualmente espaçadas por \(\pi/7\).
- **Pendente:** caracterização conjunta das seis direções pares.
- **Pendente:** existência ou impossibilidade de offsets que realizem os 66 cruzamentos.
- **Não concluído:** valor exato de \(A_{13}\), atingibilidade e eventual família-limite.

## Próximo passo técnico

Resolver primeiro o sistema de restrições angulares das seis direções pares, mantendo as sete direções ímpares fixadas no heptágono projetivo regular. Só depois passar ao problema de offsets e cruzamentos. Essa separação evita confundir viabilidade angular com viabilidade geométrica.
