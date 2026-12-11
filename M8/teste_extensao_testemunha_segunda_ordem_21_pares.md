# M=8 — teste de extensão da testemunha de segunda ordem

**Classificação:** teste simbólico exato de uma extensão restrita; a falha encontrada não exclui o ramo assintótico geral.

## 1. Família testada

Partimos do esqueleto-limite
\[
P_0=(-1,0),\ P_1=(1,0),\ P_2=(0,0),\ P_3=(2,2),\
P_7=(1,-1),\ P_8=(-1,1),
\]
e usamos a testemunha de segunda ordem previamente encontrada:
\[
U_4=(-1,-5),\quad U_5=(4,-2),\quad U_6=(-2,1).
\]
A extensão testada foi
\[
P_k(\varepsilon)=(0,\varepsilon)+\varepsilon^2U_k,
\qquad k=4,5,6,
\]
mantendo os demais vértices fixos.

## 2. Método

Para cada par não consecutivo \((S_i,S_j)\), calculamos exatamente os quatro determinantes orientados
\[
[P_{i-1},P_i,P_{j-1}],\ [P_{i-1},P_i,P_j],\
[P_{j-1},P_j,P_{i-1}],\ [P_{j-1},P_j,P_i].
\]
Extraímos o primeiro coeficiente não nulo em \(\varepsilon\). Para cruzamento próprio, os produtos dos dois primeiros e dos dois últimos determinantes devem ser estritamente negativos.

## 3. Resultado

A família satisfaz os sinais dos pares \((4,6)\) e \((5,7)\), como previsto pelo certificado local de segunda ordem. Entretanto, falha em vários dos demais pares. Um exemplo imediato é \((1,5)\): como \(S_1\) permanece sobre a reta horizontal \(y=0\), enquanto os dois extremos de \(S_5\) têm coordenada vertical dominante \(+\varepsilon\), eles ficam do mesmo lado da reta-suporte de \(S_1\). Logo, \(S_1\) e \(S_5\) não se cruzam propriamente nessa família.

## 4. Interpretação lógica

A falha é da extensão restrita, não da testemunha local e nem do ramo completo. Manter \(P_0,P_1,P_2,P_3,P_7,P_8\) fixos suprimiu graus de liberdade de primeira ordem que podem ser necessários para satisfazer os demais cruzamentos.

A próxima formulação deve permitir deslocamentos de primeira ordem de todos os vértices, respeitando simultaneamente:
- as direções-limite dos oito segmentos;
- as escalas de colapso de \(S_5,S_6\);
- as desigualdades estritas dos 21 pares;
- a não concorrência tripla e a distinção dos pontos de cruzamento.

**Conclusão:** não há, neste teste, uma prova de inviabilidade nem uma construção admissível global. O resultado serve como certificado negativo para a extensão com os vértices externos congelados.
