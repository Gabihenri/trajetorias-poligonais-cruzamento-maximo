# M=8 — tabela exata das identificações dos seis grupos por pares com colapso

**Classificação:** consequência combinatória rigorosa do lema de colapso. Não elimina, por si só, nenhum ramo geométrico.

## 1. Quatro tipos de colapso

Defina os quatro tipos de pares rígidos:
\[
A=(S_1,S_2),\quad B=(S_3,S_4),\quad
C=(S_5,S_6),\quad D=(S_7,S_8).
\]
Marcamos um tipo quando pelo menos um dos dois segmentos desse par tem vetor-limite nulo. O lema de colapso fornece as identificações:
\[
\begin{array}{c|c}
\text{tipo}&\text{grupos identificados}\\\hline
A&R_1=R_2=R_3\\
B&R_1=R_4=R_5\\
C&R_2=R_4=R_6\\
D&R_3=R_5=R_6
\end{array}
\]
A tabela classifica as identificações necessárias, não a existência de sequências com cada padrão.

## 2. Um tipo marcado

| Tipos marcados | Classe identificada | Grupos ainda não identificados por essa relação |
|---|---|---|
| \(A\) | \(\{1,2,3\}\) | \(4,5,6\) |
| \(B\) | \(\{1,4,5\}\) | \(2,3,6\) |
| \(C\) | \(\{2,4,6\}\) | \(1,3,5\) |
| \(D\) | \(\{3,5,6\}\) | \(1,2,4\) |

## 3. Dois tipos marcados

Qualquer par de tipos distintos identifica cinco dos seis grupos:

| Tipos marcados | Classe identificada | Grupo restante |
|---|---|---|
| \(A,B\) | \(\{1,2,3,4,5\}\) | \(6\) |
| \(A,C\) | \(\{1,2,3,4,6\}\) | \(5\) |
| \(A,D\) | \(\{1,2,3,5,6\}\) | \(4\) |
| \(B,C\) | \(\{1,2,4,5,6\}\) | \(3\) |
| \(B,D\) | \(\{1,3,4,5,6\}\) | \(2\) |
| \(C,D\) | \(\{2,3,4,5,6\}\) | \(1\) |

## 4. Três ou quatro tipos marcados

Qualquer escolha de três tipos identifica todos os seis grupos:
\[
\begin{aligned}
A\cup B\cup C&=\{1,2,3,4,5,6\},\\
A\cup B\cup D&=\{1,2,3,4,5,6\},\\
A\cup C\cup D&=\{1,2,3,4,5,6\},\\
B\cup C\cup D&=\{1,2,3,4,5,6\}.
\end{aligned}
\]
O mesmo vale quando os quatro tipos estão marcados. Portanto, se houver ao menos um segmento colapsado em três dos quatro pares rígidos, todos os 21 cruzamentos obrigatórios têm um único ponto-limite comum.

## 5. O que a tabela não permite concluir

1. Identificação de pontos-limite não é igualdade dos cruzamentos em uma trajetória finita.
2. Mesmo a concentração dos 21 cruzamentos em um único ponto-limite não viola, isoladamente, a admissibilidade finita.
3. Um tipo marcado não informa qual membro do par colapsa. Essa distinção é necessária para determinar quais vértices consecutivos coincidem e quais segmentos não colapsados passam pelo ponto de concentração.
4. Se um tipo não está marcado, ambos os segmentos desse par têm comprimento-limite positivo; se está marcado, um ou ambos podem colapsar. O caso em que ambos colapsam é distinto do caso em que apenas um colapsa.
5. A normalização \(\max_i|v_i^\ast|=1\) exclui apenas o padrão em que todos os oito segmentos colapsam.

## 6. Consequência estratégica

A análise dos ramos pode ser organizada em duas camadas:
- primeiro, escolher um subconjunto não vazio de \(\{A,B,C,D\}\), que determina a partição dos seis grupos pela tabela;
- depois, para cada tipo marcado, distinguir qual dos dois segmentos colapsa (ou se ambos), e usar os vértices compartilhados para obter incidências e alinhamentos adicionais.

A tabela reduz a contabilidade das identificações a 15 padrões não vazios: quatro de um tipo, seis de dois tipos, quatro de três tipos e um de quatro tipos. Ela não substitui a análise geométrica já existente dos subramos, em particular os ramos detalhados de \(S_5^\ast=0\).
