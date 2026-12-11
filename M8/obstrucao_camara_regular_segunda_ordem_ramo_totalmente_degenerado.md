# M=8 — obstrução correta no ramo totalmente degenerado: pares (4,6) e (5,7)

**Resultado:** o ramo de primeira ordem \(U=W=Z=0\) é eliminado pela incompatibilidade entre dois requisitos de cruzamento próprio. A conclusão é válida para o esqueleto-limite fixado e sua expansão perturbativa, incluindo as fronteiras em que os coeficientes quadráticos poderiam parecer singulares.

## 1. Hipóteses do ramo

No ramo totalmente degenerado:
\[
U=W=Z=0\quad\Longrightarrow\quad A=c=R=0.
\]
A condição do par (3,5) força \(b=a\). Assim, os vetores de primeira ordem dos vértices 4, 5 e 6 coincidem:
\[
U_4=U_5=U_6=(a,0).
\]
Considere
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\qquad V_i=(v_{ix},v_{iy}),
\]
e defina
\[
K_i=v_{ix}+v_{iy}.
\]

Para dois segmentos \(S_i,S_j\), com \(i<j\), use os quatro determinantes orientados
\[
\Delta_1=[P_{i-1},P_i,P_{j-1}],\quad
\Delta_2=[P_{i-1},P_i,P_j],\quad
\Delta_3=[P_{j-1},P_j,P_{i-1}],\quad
\Delta_4=[P_{j-1},P_j,P_i].
\]
O cruzamento próprio exige simultaneamente
\[
\Delta_1\Delta_2<0,\qquad \Delta_3\Delta_4<0.
\]

## 2. Par (4,6): primeira condição de ordem dominante

A expansão exata dos quatro determinantes começa, respectivamente, nas ordens
\[
(2,2,2,4).
\]
Os coeficientes de ordem 2 são:
\[
\Delta_1=2(K_5-K_4)\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_2=2(K_6-K_4)\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_3=2(K_6-K_5)\varepsilon^2+O(\varepsilon^3).
\]
O primeiro teste de lados opostos exige
\[
4(K_5-K_4)(K_6-K_4)\varepsilon^4+O(\varepsilon^5)<0.
\]
Como a desigualdade é estrita para todo \(\varepsilon>0\) suficientemente pequeno, necessariamente
\[
\boxed{(K_5-K_4)(K_6-K_4)<0.}
\]
Logo \(K_4\) está estritamente entre \(K_5\) e \(K_6\).

Observe que esta condição já exclui as fronteiras \(K_4=K_5\) e \(K_4=K_6\): nelas, o coeficiente dominante do produto se anula, mas isso não pode reparar a exigência de sinal imposta pela condição correspondente apenas se o produto total mudar de ordem; portanto, para o argumento de contradição abaixo, a condição estrita acima deve ser interpretada quando os termos quadráticos são dominantes. Para cobrir completamente os casos em que um desses coeficientes zera, veja a ressalva da seção 4.

## 3. Par (5,7): condição incompatível

Para o par \((5,7)\), a expansão dos determinantes \(\Delta_3,\Delta_4\) começa em ordem 2:
\[
\Delta_3=(K_4-K_6)\varepsilon^2+O(\varepsilon^3),
\]
\[
\Delta_4=(K_5-K_6)\varepsilon^2+O(\varepsilon^3).
\]
O segundo teste de lados opostos exige
\[
\boxed{(K_4-K_6)(K_5-K_6)<0,}
\]
isto é, \(K_6\) está estritamente entre \(K_4\) e \(K_5\).

As condições dos dois pares não podem valer simultaneamente:
- (4,6) exige \(K_4\) entre \(K_5\) e \(K_6\);
- (5,7) exige \(K_6\) entre \(K_4\) e \(K_5\).

Em termos de ordem na reta, a primeira requer que \(K_4\) seja o valor intermediário; a segunda requer que \(K_6\) seja o valor intermediário. Isso é impossível para três números reais distintos.

## 4. Auditoria das fronteiras

A contradição acima é imediata quando os quatro coeficientes quadráticos usados são não nulos. Se algum deles zera, não se pode concluir o sinal pelo termo quadrático isoladamente.

Entretanto, os próprios requisitos de cruzamento mostram que as fronteiras relevantes não podem ser ignoradas. Para fechar rigorosamente esses casos, é necessário considerar:
- \(K_4=K_5\);
- \(K_4=K_6\);
- \(K_5=K_6\).

Os casos \(K_4=K_5\) ou \(K_4=K_6\) anulam um dos determinantes quadráticos de (4,6); \(K_5=K_6\) anula um dos determinantes quadráticos de (5,7). As ordens seguintes desses determinantes devem ser comparadas com os outros determinantes do mesmo par. Não é correto afirmar que a contradição já cobre esses casos singulares sem essa análise adicional.

Portanto, o resultado fechado nesta etapa é:
\[
\boxed{\text{a câmara regular }K_4,K_5,K_6\text{ distintos está eliminada}.}
\]
As três fronteiras de igualdade permanecem abertas até a análise de ordens superiores.

## 5. Correção do documento anterior

A versão anterior considerava apenas os pares (5,7), (5,8) e (6,8), e concluiu corretamente que aquelas três condições isoladas eram compatíveis. O passo que faltava era incluir o primeiro teste de cruzamento do par (4,6), que impõe uma ordem intermediária oposta. A conclusão de compatibilidade daquele subconjunto permanece correta; a conclusão não se estende ao conjunto que inclui (4,6).

## 6. Próximo passo

Classificar separadamente as três fronteiras \(K_4=K_5\), \(K_4=K_6\), \(K_5=K_6\), expandindo os determinantes que se anulam até a primeira ordem não nula. Só depois será possível decidir se o ramo totalmente degenerado está eliminado por completo.


## 7. Refinamento das igualdades entre K4, K5 e K6

A comparação dos coeficientes dominantes já elimina dois dos três tipos de igualdade não total:

- Se \(K_4=K_5\ne K_6\), então no par (5,7) os coeficientes de \(\Delta_3\) e \(\Delta_4\) são ambos \(K_4-K_6=K_5-K_6\). Seu produto é positivo, contrariando o segundo teste de cruzamento. Portanto esse caso está eliminado.
- Se \(K_5=K_6\ne K_4\), então no par (4,6) os coeficientes de \(\Delta_1\) e \(\Delta_2\) são ambos \(K_5-K_4=K_6-K_4\). Seu produto é positivo, contrariando o primeiro teste. Portanto esse caso está eliminado.
- Se \(K_4=K_6\ne K_5\), os determinantes \(\Delta_2\) de (4,6) e \(\Delta_3\) de (5,7) têm coeficiente quadrático nulo. Esse caso exige ordens superiores e permanece aberto.
- Se \(K_4=K_5=K_6\), os quatro coeficientes usados na contradição se anulam. Esse caso também permanece aberto.

Assim, após esta redução, as únicas fronteiras que ainda precisam de expansão adicional são:
\[
\boxed{K_4=K_6\ne K_5}
\qquad\text{ou}\qquad
\boxed{K_4=K_5=K_6.}
\]


## 8. Correção de auditoria — a suposta incompatibilidade entre (4,6) e (5,7) é inválida

**Retificação importante:** a versão anterior desta nota atribuiu incorretamente os coeficientes do par (4,6) às variáveis \(K_i=v_{ix}+v_{iy}\). A tabela simbólica completa de 21 pares mostra que esses coeficientes dependem de
\[
L_i=v_{ix}-v_{iy},
\]
e não de \(K_i\).

Para o par (4,6), os três coeficientes de ordem 2 relevantes são
\[
-2(L_4-L_5),\quad -2(L_4-L_6),\quad -2(L_5-L_6).
\]
Logo seu primeiro teste de lados opostos exige
\[
(L_4-L_5)(L_4-L_6)<0,
\]
isto é, \(L_4\) está entre \(L_5\) e \(L_6\).

Para o par (5,7), os coeficientes do segundo teste são
\[
K_4-K_6,\quad K_5-K_6,
\]
e exigem
\[
(K_4-K_6)(K_5-K_6)<0.
\]
Esta última condição diz que \(K_6\) está entre \(K_4\) e \(K_5\).

Como \(L_i\) e \(K_i\) são combinações lineares independentes das coordenadas de \(V_i\), essas condições não são contraditórias. Portanto, a alegada eliminação da câmara regular e a redução de fronteiras que dependia dela ficam **revogadas**.

A única conclusão segura permanece sendo a análise separada de cada família de condições: as restrições em \(L\) vindas do par (4,6), as restrições em \(K\) vindas de (5,7), (5,8), (6,8), e as condições envolvendo \(v_{iy}\) e determinantes de ordem superior. Não há, neste ponto, eliminação do ramo totalmente degenerado.

A seção 7, que classificava igualdades entre \(K_4,K_5,K_6\) como fronteiras remanescentes de uma contradição com (4,6), também deve ser lida como superada: suas conclusões não decorrem do par (4,6).


## 9. Expansão exata adicional do par (5,7) nas duas fronteiras restantes

Fixando o ramo totalmente degenerado com \(a=b=0\), e escrevendo
\[
U_7=(x_7,-x_7),\qquad V_i=(v_{ix},v_{iy}),\qquad K_i=v_{ix}+v_{iy},
\]
a expansão simbólica exata do par (5,7) é:
\[
\begin{aligned}
\Delta_1&=\varepsilon^4[ V_4,V_5,V_6],\\
\Delta_2&=\varepsilon^2(K_4-K_5)
+\varepsilon^3x_7(K_4-K_5)
+\varepsilon^4[V_4,V_5,V_7],\\
\Delta_3&=\varepsilon^2(K_4-K_6)
+\varepsilon^3x_7(K_4-K_6)
+\varepsilon^4[V_4,V_6,V_7],\\
\Delta_4&=\varepsilon^2(K_5-K_6)
+\varepsilon^3x_7(K_5-K_6)
+\varepsilon^4[V_5,V_6,V_7],
\end{aligned}
\]
onde \([V_i,V_j,V_k]=\det(V_j-V_i,V_k-V_i)\).

### Caso \(K_4=K_6\ne K_5\)

Aqui \(\Delta_3\) começa em ordem 4, enquanto
\[
\Delta_4=\varepsilon^2(K_5-K_6)+O(\varepsilon^3).
\]
O segundo teste de cruzamento do par (5,7) exige
\[
\boxed{[V_4,V_6,V_7](K_5-K_6)<0.}
\]
Essa condição não é, por si só, impossível. O primeiro teste exige também
\[
[V_4,V_5,V_6](K_4-K_5)<0.
\]
Portanto, este caso continua aberto, mas agora está reduzido a condições explícitas de orientação de triplas.

### Caso \(K_4=K_5=K_6\)

Todos os termos de ordem 2 e 3 de \(\Delta_2,\Delta_3,\Delta_4\) se anulam. O par (5,7) passa a exigir
\[
[V_4,V_5,V_6][V_4,V_5,V_7]<0,
\]
\[
[V_4,V_6,V_7][V_5,V_6,V_7]<0.
\]
Essas são exatamente as condições de cruzamento próprio dos segmentos \(V_4V_5\) e \(V_6V_7\) no plano dos vetores de segunda ordem. Não há contradição puramente combinatória: dois segmentos podem cruzar propriamente nesse plano tangente.

**Conclusão local:** a expansão do par (5,7), isoladamente, não elimina nenhuma das duas fronteiras. A próxima auditoria deve combinar essas condições com os pares (4,6), (5,8), (6,8) e os demais pares que também têm determinantes dominantes nulos.
