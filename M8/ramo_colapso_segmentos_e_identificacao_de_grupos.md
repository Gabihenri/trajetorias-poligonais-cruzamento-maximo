# M=8 — ramo de colapso de segmentos e identificação dos grupos-limite

**Classificação:** lema necessário rigoroso e consequências geométricas condicionais para sequências quase ótimas. Não constitui contradição nem prova de existência.

## 1. Configuração compactada

Considere uma sequência admissível \(P^{(n)}\) com oito segmentos e
\[
a(P^{(n)})\longrightarrow \frac{\sqrt2}{2}.
\]
Aplique semelhanças para normalizar
\[
P_0^{(n)}=0,\qquad \max_i|v_i^{(n)}|=1,
\quad v_i^{(n)}=P_i^{(n)}-P_{i-1}^{(n)}.
\]
Extraindo uma subsequência, todos os vetores \(v_i^{(n)}\) convergem a vetores \(v_i^\ast\), com
\[
\max_i|v_i^\ast|=1.
\]
Em particular, pelo menos um segmento-limite é não degenerado. Os vértices também convergem, pois são somas parciais dos vetores.

Para cada par não consecutivo \(i,j\), o cruzamento \(X_{ij}^{(n)}\) pertence ao segmento \(S_i^{(n)}\). Extraindo uma subsequência comum, todos os 21 cruzamentos convergem.

## 2. Lema de colapso

Se, para algum índice \(i\),
\[
v_i^\ast=0,
\]
então \(P_{i-1}^\ast=P_i^\ast=:Q\). Como
\[
X_{ij}^{(n)}\in S_i^{(n)}
\quad\text{e}\quad
\operatorname{diam}(S_i^{(n)})=|v_i^{(n)}|\to0,
\]
para todo \(j\) não consecutivo a \(i\),
\[
\boxed{X_{ij}^{(n)}\longrightarrow Q.}
\]
Logo, todos os cruzamentos incidentes ao segmento colapsado têm o mesmo ponto-limite.

Em termos dos seis grupos \(C_r\), o perfil local já obtido mostra que o colapso de qualquer segmento identifica os três grupos que aparecem em sua linha:

| Segmento colapsado | Identificações forçadas |
|---|---|
| \(S_1\) ou \(S_2\) | \(R_1=R_2=R_3=Q\) |
| \(S_3\) ou \(S_4\) | \(R_1=R_4=R_5=Q\) |
| \(S_5\) ou \(S_6\) | \(R_2=R_4=R_6=Q\) |
| \(S_7\) ou \(S_8\) | \(R_3=R_5=R_6=Q\) |

Aqui \(R_r\) denota o limite comum dos cruzamentos da componente \(C_r\).

## 3. Restrições de alinhamento induzidas pelas direções rígidas

No limite angular quase ótimo, as direções dos segmentos pertencem às quatro classes
\[
0,\quad \pi/4,\quad \pi/2,\quad 3\pi/4\pmod\pi,
\]
com os pares consecutivos \((1,2),(3,4),(5,6),(7,8)\) compartilhando cada classe.

Suponha, por exemplo, que \(S_1\) colapse e que \(R_1=R_2=R_3=Q\). Os segmentos \(S_3,S_4\) têm direção-limite \(\pi/4\) e ambos passam por \(Q\), pois cruzam \(S_1\) em pontos que tendem a \(Q\). Portanto, se seus vetores-limite forem não nulos, suas retas-suporte-limite coincidem com a reta de direção \(\pi/4\) que passa por \(Q\). Os cruzamentos-limite \(R_4\) e \(R_5\), incidentes a esses segmentos, pertencem a essa reta:
\[
R_4,R_5,Q\quad\text{são colineares}.
\]

Analogamente:
- \(S_5,S_6\), se não colapsados, têm retas-limite de direção \(\pi/2\) passando por \(Q\), e daí \(Q,R_4,R_6\) são colineares;
- \(S_7,S_8\), se não colapsados, têm retas-limite de direção \(3\pi/4\) passando por \(Q\), e daí \(Q,R_5,R_6\) são colineares.

Essas três retas podem ser distintas e concorrentes em \(Q\). Assim, as colinearidades são restrições necessárias, mas ainda não contradizem a geometria.

**Hipótese indispensável:** a conclusão sobre a reta-suporte de um segmento usa que seu vetor-limite é não nulo. Se o próprio segmento colapsa, sua direção angular da sequência não define uma reta-suporte-limite com extensão positiva.

## 4. Um caso de propagação

Se dois segmentos colapsados pertencem a pares rígidos diferentes, as identificações podem se combinar. Por exemplo:
- colapso de \(S_1\) identifica \(R_1,R_2,R_3\);
- colapso de \(S_3\) identifica \(R_1,R_4,R_5\).

Logo
\[
R_1=R_2=R_3=R_4=R_5.
\]
Se também colapsar algum segmento de \(S_5,S_6\), então \(R_6\) é identificado e todos os 21 cruzamentos têm um único ponto-limite.

Isso não é proibido pela admissibilidade finita: os 21 cruzamentos podem ser distintos em cada \(n\) e convergir todos a um mesmo ponto quando \(n\to\infty\).

## 5. Consequência para a estratégia de prova

O estudo de \(A_8\) deve separar:
1. **Ramo sem colapso:** todos os oito vetores-limite são não nulos. As direções-limite determinam retas-suporte e a ordem dos pontos-limite pode ser investigada em cada reta.
2. **Ramo com colapso:** ao menos um vetor-limite é zero. As identificações da tabela reduzem o número de pontos-limite; as direções dos segmentos não colapsados impõem alinhamentos adicionais.
3. **Ramo de colapso múltiplo:** aplicar a união transitiva das identificações. Com dois colapsos em pares rígidos diferentes, cinco dos seis grupos já se identificam; com colapso em três pares rígidos diferentes, todos os seis grupos se identificam.

Não se deve inferir que um ramo é impossível apenas porque vários cruzamentos-limite coincidem. A proibição de concorrência tripla e de cruzamentos coincidentes é uma condição para cada trajetória finita, não necessariamente para seu limite degenerado.

## 6. Próximo teste

Para cada um dos quatro pares rígidos, registrar separadamente os dois comprimentos-limite. Há quatro estados possíveis por par: nenhum colapsa, apenas o primeiro colapsa, apenas o segundo colapsa, ou ambos colapsam. Para uma primeira classificação das identificações entre grupos, basta marcar um bit por par indicando se pelo menos um dos dois segmentos colapsa; isso produz 16 padrões de incidência. Depois, cada padrão deve ser refinado para distinguir qual membro colapsa (até 256 padrões detalhados). O padrão em que os oito segmentos colapsam é excluído por \(\max_i|v_i^\ast|=1\). Derivar para cada padrão:
- as identificações entre \(R_1,\ldots,R_6\);
- as retas-suporte-limite dos pares não colapsados;
- as incidências entre pontos \(R_r\) nessas retas.

O objetivo é reduzir os ramos possíveis antes de atacar as desigualdades de ordem. Nenhum ramo foi declarado impossível nesta etapa.
