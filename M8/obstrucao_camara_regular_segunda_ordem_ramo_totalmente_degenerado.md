# M=8 — revisão da análise de segunda ordem no ramo totalmente degenerado

**Correção de auditoria:** a versão anterior deste documento afirmava uma contradição entre intervalos. Essa conclusão estava errada: os intervalos não são disjuntos quando \(K_6\) está entre \(K_4\) e \(K_5\). O ramo não foi eliminado por esse argumento.

## 1. Ramo e redução necessária

No ramo
\[
U=W=Z=0\quad\Longrightarrow\quad A=c=R=0,
\]
temos \(q=-a\), \(r=a\). O par (3,5), se \(a-b\ne0\), tem os dois primeiros determinantes com o mesmo sinal na ordem dominante. Portanto:
\[
\boxed{b=a.}
\]
Esta é uma condição necessária para o ramo.

Escrevemos
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\qquad V_i=(v_{ix},v_{iy}),
\]
e definimos
\[
K_i=v_{ix}+v_{iy}.
\]

## 2. Condições dominantes dos pares (5,7), (5,8), (6,8)

O recálculo simbólico exato dá:

### Par (5,7)

Os quatro determinantes começam nas ordens \((4,2,2,2)\). Para o segundo teste de lados opostos, os coeficientes quadráticos das entradas 3 e 4 são
\[
K_4-K_6,\qquad K_5-K_6.
\]
Logo:
\[
\boxed{(K_4-K_6)(K_5-K_6)<0.}
\]
Isto significa que \(K_6\) está estritamente entre \(K_4\) e \(K_5\).

### Par (5,8)

O primeiro produto dos coeficientes dominantes é
\[
(K_4-K_5)(K_5-K_4)=-(K_4-K_5)^2<0,
\]
desde que \(K_4\ne K_5\). O segundo teste exige
\[
\boxed{(M-2K_4)(M-2K_5)<0,\qquad M=K_7+K_8.}
\]
Assim, \(M/2\) está entre \(K_4\) e \(K_5\).

### Par (6,8)

Analogamente, o primeiro produto exige \(K_5\ne K_6\), e o segundo:
\[
\boxed{(M-2K_5)(M-2K_6)<0.}
\]
Assim, \(M/2\) está entre \(K_5\) e \(K_6\).

## 3. As condições são compatíveis

Sem perda de generalidade, suponha
\[
K_4<K_6<K_5.
\]
Então
\[
(K_4,K_5)\cap(K_6,K_5)=(K_6,K_5)\ne\varnothing.
\]
Logo basta escolher
\[
K_6<M/2<K_5.
\]
Por exemplo:
\[
K_4=0,\qquad K_6=1,\qquad K_5=2,\qquad M=3.
\]
Esses valores satisfazem estritamente as três condições:
\[
(K_4-K_6)(K_5-K_6)<0,
\]
\[
(M-2K_4)(M-2K_5)<0,
\]
\[
(M-2K_5)(M-2K_6)<0.
\]

Portanto, **não há contradição** entre esses três pares. A afirmação anterior de que os intervalos eram disjuntos deve ser descartada.

## 4. O que ainda precisa ser resolvido

Esta compatibilidade não prova existência. Outros pares impõem condições independentes, inclusive:
- pares (1,5) e (1,6), envolvendo as componentes \(v_{iy}\);
- pares (2,5), (2,6), (3,5), (3,6), (4,6), que podem envolver determinantes de segunda, terceira ou quarta ordem;
- pares (2,8), (3,8), (4,8), e demais cruzamentos obrigatórios.

A tarefa correta agora é resolver conjuntamente as condições dominantes dos 21 pares, permitindo que cada determinante use sua primeira ordem não nula. Se uma desigualdade dominante se anular, a análise deve avançar para a próxima ordem; não se pode simplesmente supor coeficientes genéricos.

## 5. Estado lógico

- Provado neste ramo: \(b=a\) é necessário.
- Provado: as condições dos pares (5,7), (5,8), (6,8) reduzem às desigualdades acima.
- Provado: essas três desigualdades são simultaneamente satisfatíveis.
- Não provado: existência de uma perturbação que satisfaça todos os 21 pares.
- Não provado: impossibilidade do ramo totalmente degenerado.

Esta revisão substitui a conclusão de eliminação da câmara regular de segunda ordem que constava na versão anterior.
