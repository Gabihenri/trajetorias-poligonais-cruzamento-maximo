# M=7 — redução das ordens de inclinação a 32 sistemas lineares

## Objetivo

Dar um procedimento finito, completo e reproduzível para filtrar as 2.520 ordens estritas das inclinações. O procedimento usa somente as condições necessárias e suficientes de interioridade dos cinco segmentos internos. Não usa as 35 condições de não concorrência tripla; estas entram numa etapa posterior.

## 1. Normalização das ordens

Como todas as inclinações são distintas, uma permutação `pi=(pi_1,...,pi_7)` descreve sua ordem crescente. A transformação afim comum nas inclinações permite fixar (t_1<t_3), restando (7!/2=2.520) ordens.

Para cada ordem, tome (t_i) igual à posição de (i) na permutação. Essa escolha não perde generalidade: somente a ordem dos (t_i) aparece nos sinais dos denominadores das diferenças de abscissas.

## 2. A interioridade é uma união de 32 cones lineares

Para cada segmento interno (i=2,...,6), os quatro cruzamentos com segmentos não adjacentes devem ficar entre os dois vértices vizinhos na reta (L_i). Há duas possibilidades para a ordem dos vértices vizinhos:
[
x_{i,i-1}<x_{i,i+1}
quad	ext{ou}quad
x_{i,i+1}<x_{i,i-1}.
]
Escolha um bit (b_iin{0,1}) para cada um dos cinco segmentos. Isso produz (2^5=32) orientações.

Fixada uma orientação, as 40 desigualdades de interioridade são estritamente lineares nas sete variáveis (z_1,...,z_7), pois
[
x_{ij}=rac{z_i-z_j}{t_i-t_j}
]
e os (t_i) são constantes racionais (posições inteiras). Por exemplo, se (b_i=0), para cada (j
otin{i-1,i,i+1}) exigimos
[
x_{ij}-x_{i,i-1}>0,
qquad
x_{i,i+1}-x_{ij}>0.
]
Se (b_i=1), invertem-se as duas desigualdades.

Portanto, para cada permutação, a existência de uma configuração que satisfaça a interioridade dos segmentos internos equivale à viabilidade de pelo menos um dos 32 sistemas homogêneos estritos, cada um com 40 desigualdades.

## 3. Conversão de desigualdades estritas em LP com margem

Escreva cada uma das 20 desigualdades como
[
a_ellcdot z>0,qquad ell=1,...,20,
]
com coeficientes racionais. O sistema estrito é viável se, e somente se, o seguinte problema tem ótimo estritamente positivo:
[
egin{array}{ll}
	ext{maximizar}&delta\
	ext{sujeito a}&a_ellcdot zgeqdeltaquad(ell=1,...,20),\
&-1leq z_ileq1quad(i=1,...,7).
end{array}
]

**Prova da equivalência.** Se existe (z) com todas as formas lineares positivas, subtraia a média das coordenadas (as formas são invariantes por translação vertical (z_imapsto z_i+c)) e multiplique (z) por um fator positivo suficientemente pequeno para obter (|z_i|leq1). Como há um número finito de desigualdades, o mínimo das 40 formas lineares continua estritamente positivo; pode-se tomar esse mínimo como (delta>0). Reciprocamente, uma solução com (delta>0) satisfaz todas as desigualdades estritamente.

A normalização (|z_i|leq1) não elimina soluções, e o máximo existe porque o domínio em (z) é compacto. O problema é um LP com dados racionais.

## 4. O que o filtro pode concluir

Para cada uma das 2.520 ordens:
- se todos os 32 LPs forem inviáveis, a ordem é impossível por interioridade, independentemente das condições de concorrência tripla;
- se algum LP tiver ótimo positivo, a ordem sobrevive ao filtro de interioridade;
- sobreviver não prova admissibilidade: ainda é necessário impor os 35 determinantes não nulos, a geometria dos segmentos extremos e as demais condições do problema.

A decisão matemática exata pode ser feita com aritmética racional e certificados de Farkas para os LPs inviáveis, e uma testemunha racional para os LPs viáveis. Um solver em ponto flutuante serve apenas para triagem: valores próximos de zero ou status numérico inconclusivo devem ser reavaliados exatamente.

## 5. Escopo e estado

Esta redução é uma equivalência matemática, não uma conjectura. Ela reduz a busca global a, no máximo, (2.520\times32=80.640) sistemas de 20 desigualdades lineares em seis variáveis livres após fixar a translação comum z_1=0, mais a variável de margem \\(\\delta\\).

**Ainda não foi executada a enumeração completa**, nem foram obtidos certificados exatos para as ordens eliminadas. Uma triagem preliminar com solver numérico foi interrompida e não produziu classificação utilizável; nenhum resultado dessa tentativa é tratado como prova. Portanto, não se afirma aqui quantas ordens sobrevivem. O resultado deste documento é o método completo para realizar a filtragem sem confundir ausência de testemunha numérica com impossibilidade.

## 6. Próxima etapa

Implementar a enumeração, registrar para cada par (permutação, orientação) o status do LP e extrair:
1. testemunhas racionais para os sistemas viáveis;
2. certificados duais racionais para os sistemas inviáveis;
3. uma tabela de ordens sobreviventes, sem ainda chamá-las de configurações geométricas admissíveis.


## Errata de contagem — 2026-12-11

Cada um dos cinco segmentos internos tem quatro cruzamentos não adjacentes. Fixada a orientação dos dois vértices extremos, cada cruzamento exige duas desigualdades: estar depois do extremo inferior e antes do extremo superior. Logo são **40 desigualdades estritas**, não 20. O número de sistemas permanece 80.640 (2.520 ordens × 32 orientações), mas cada LP tem 40 restrições de margem. Esta errata substitui as contagens anteriores neste documento.
