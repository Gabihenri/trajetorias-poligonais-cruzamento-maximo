# Classificação inicial dos padrões de degeneração — M6

**Data:** 10/12/2026  
**Classificação:** redução estrutural demonstrada; não é contradição nem determinação de A6.

## 1. Ponto de partida

Considere uma sequência admissível de trajetórias M6, normalizada por diâmetro, com
\[
a(P^{(n)})\to\sqrt3/2.
\]
Pelos resultados anteriores, algum segmento tende a comprimento zero ao longo de subsequência. Por reversão, podemos estudar o caso \(|S_1|\to0\).

A propagação já demonstrada implica
\[
\min(|S_3|,|S_4|)\to0,\qquad
\min(|S_5|,|S_6|)\to0.
\]
Logo, todo padrão limite nessa subsequência contém S1 e pelo menos um índice de cada par {3,4} e {5,6}. Os quatro padrões mínimos são
\[
\{1,3,5\},\quad\{1,3,6\},\quad
\{1,4,5\},\quad\{1,4,6\}.
\]
“Padrão mínimo” não significa que os outros três segmentos tenham limite de comprimento positivo.

## 2. Caso especial: os três segmentos ímpares degeneram

Suponha adicionalmente
\[
|S_1|,|S_3|,|S_5|\to0.
\]
Como os três pares (1,3), (1,5), (3,5) são não consecutivos, seus cruzamentos próprios existem. Denote-os por X13, X15 e X35.

Como X13 e X15 pertencem a S1,
\[
|X_{13}-X_{15}|\le |S_1|\to0.
\]
Analogamente, X13 e X35 pertencem a S3, e X15 e X35 pertencem a S5. Portanto os três pontos de cruzamento convergem para um mesmo ponto C, após a normalização e passagem a subsequência.

A estabilidade angular fornece que as direções ímpares se aproximam de três direções equiespaçadas módulo π. Em particular, os ângulos entre quaisquer duas dessas direções permanecem separados de zero.

Agora observe os segmentos pares:
- S2 cruza S5;
- S4 cruza S1;
- S6 cruza S1 (e também S3).

Como os segmentos ímpares degeneram e seus cruzamentos mútuos convergem a C, cada um desses cruzamentos de um segmento par com um ímpar também fica a distância tendendo a zero de C. Assim, cada reta-suporte par passa a distância tendendo a zero de C.

Além disso, as direções pares também se aproximam de três direções equiespaçadas, pela estabilidade angular aplicada ao trio (2,4,6). Logo, as interseções dos pares de retas-suporte pares convergem a C: para duas retas cujas direções permanecem angularmente separadas, a posição da interseção varia continuamente com as distâncias dos pontos de passagem a C.

Como S2,S4,S6 cruzam-se dois a dois propriamente, seus três cruzamentos de segmentos também convergem a C.

## 3. Interpretação correta

O limite geométrico apresenta uma configuração degenerada em que os três segmentos ímpares colapsam no ponto C e as três retas-suporte pares também passam por C no limite. Isso **não** contradiz a admissibilidade de cada trajetória da sequência: a concorrência tripla ocorre apenas na configuração-limite, não necessariamente em qualquer termo finito.

Portanto, o argumento identifica uma geometria-limite altamente singular, mas não exclui esse padrão. Para obter contradição será necessário usar informação de primeira ordem (taxas e lados de aproximação), ou a ordem dos parâmetros de interseção nos segmentos, não apenas a convergência dos pontos.

## 4. Próximos testes

1. Examinar os outros três padrões mínimos e suas variantes com segmentos adicionais degenerando.
2. No padrão {1,3,5}, introduzir coordenadas locais em torno de C e comparar os sinais orientados dos cruzamentos pares/ímpares.
3. Verificar se a ordem dos cruzamentos em cada segmento força concorrência exata ou sobreposição em algum termo.

## 5. Dependências

Usa a estabilidade angular perto de √3/2, a propagação da degeneração e a admissibilidade de cruzamentos próprios de todos os pares não consecutivos. Não usa nem demonstra a existência de uma sequência quase ótima.

**Conclusão:** redução dos padrões mínimos e descrição do limite no caso {1,3,5}; A6 permanece em aberto.
