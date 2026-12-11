# M=8 — obstrução de ordem vertical pelos pares (4,6) e (5,7)

**Classificação:** obstrução rigorosa para o regime de primeira escala em que os deslocamentos verticais dominantes de P4, P5 e P6 são distintos. Não exclui regimes com escalas hierárquicas ou coincidências nos coeficientes dominantes.

## 1. Modelo assintótico

Usamos o esqueleto representativo
\[
P_0^*=(-1,0),\ P_1^*=(1,0),\ P_2^*=P_4^*=P_5^*=P_6^*=O,\
P_3^*=(2,2),\ P_7^*=(1,-1),\ P_8^*=(-1,1).
\]
Escrevemos, para k=4,5,6,
\[
P_k(\varepsilon)=(a\varepsilon+O(\varepsilon^2),\ v_k\varepsilon+O(\varepsilon^2)).
\]
A igualdade do coeficiente horizontal a é necessária para que S5 e S6 tenham direção-limite vertical, quando seus comprimentos são da ordem de ε e os coeficientes verticais dominantes são não nulos.

## 2. Condição do par (S4,S6)

Os segmentos são S4=[P3,P4] e S6=[P5,P6]. Para que se cruzem propriamente, os pontos P5 e P6 devem ficar em lados opostos da reta orientada P3P4. Os determinantes relevantes têm coeficientes dominantes
\[
[P_3,P_4,P_5]_{\varepsilon}=2(v_4-v_5),\qquad
[P_3,P_4,P_6]_{\varepsilon}=2(v_4-v_6).
\]
O produto precisa ser negativo:
\[
\boxed{(v_4-v_5)(v_4-v_6)<0.}\tag{I}
\]
Logo v4 está estritamente entre v5 e v6.

## 3. Condição do par (S5,S7)

Os segmentos são S5=[P4,P5] e S7=[P6,P7]. Para cruzamento próprio, P4 e P5 devem ficar em lados opostos da reta orientada P6P7. Os determinantes relevantes têm coeficientes dominantes
\[
[P_6,P_7,P_4]_{\varepsilon}=v_4-v_6,\qquad
[P_6,P_7,P_5]_{\varepsilon}=v_5-v_6.
\]
Portanto:
\[
\boxed{(v_4-v_6)(v_5-v_6)<0.}\tag{II}
\]
Logo v6 está estritamente entre v4 e v5.

## 4. Contradição de ordem

As desigualdades (I) e (II) não podem valer simultaneamente. Para três números reais distintos, exatamente um deles pode estar entre os outros dois. As duas condições exigem que v4 e v6 sejam, ambos, o elemento intermediário.

Assim, **não existe perturbação admissível nesse regime de primeira escala com v4,v5,v6 distintos**.

A conclusão é independente dos demais 19 pares: dois requisitos de cruzamento próprio já são incompatíveis.

## 5. Limite lógico: regimes não excluídos

A obstrução usa que os coeficientes dominantes v4,v5,v6 são distintos e que os deslocamentos verticais relevantes aparecem na mesma escala ε. Se algum dos seguintes ocorrer, os coeficientes acima podem anular-se e a primeira escala deixa de decidir:
- v4=v5, v4=v6 ou v5=v6;
- um dos segmentos S5 ou S6 colapsa em escala menor que ε;
- os deslocamentos horizontais ou verticais exigem escalas hierárquicas diferentes.

Nesses casos, é necessário reescalar os parâmetros e repetir o argumento na primeira ordem não nula. Não é correto estender a contradição a esses ramos sem esse cálculo.

## 6. Consequência para M=8

O ramo representativo com S5*=S6*={O}, S7* não degenerado e S7* contido em S8* perde toda a possibilidade de aproximação regular em que S5,S6 têm comprimentos da mesma ordem ε e os três vértices P4,P5,P6 se separam verticalmente nessa ordem.

O resultado ainda não prova A8<√2/2 nem exclui a existência de sequências quase ótimas com colapsos em escalas diferentes. A próxima etapa é classificar os casos de coeficientes dominantes coincidentes e as escalas hierárquicas, sem presumir que os segmentos S5,S6 tenham a mesma ordem de comprimento.
