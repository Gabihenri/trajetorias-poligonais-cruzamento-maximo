# M=8 — primeira linearização do esqueleto excepcional S5*=S6*=0

**Classificação:** cálculo exato de primeira ordem para uma configuração-limite representativa; não é prova de existência nem de impossibilidade.

## 1. Configuração-limite usada

Tomamos O=(0,0) e a configuração representativa

\[
\begin{aligned}
&P_0=(-1,0),\quad P_1=(1,0),\quad P_2=(0,0),\quad P_3=(2,2),\\
&P_4=P_5=P_6=(0,0),\quad P_7=(1,-1),\quad P_8=(-1,1).
\end{aligned}
\]

Assim:
- S1*=[(-1,0),(1,0)] e S2*=[(1,0),(0,0)], logo S2* está contido em S1*;
- S3*=[O,(2,2)] e S4*=[(2,2),O], logo coincidem como segmentos e têm sentidos opostos;
- S5*=S6*={O};
- S7*=[O,(1,-1)] e S8*=[(1,-1),(-1,1)], logo S7* está contido em S8*.

A escolha é apenas um representante afim conveniente do esqueleto. Não se afirma que toda sequência quase ótima possa ser reduzida a esses comprimentos específicos sem perda.

## 2. Perturbação geral de primeira ordem

Escreva
\[
P_k(\varepsilon)=P_k^*+\varepsilon (x_k,y_k)+o(\varepsilon),
\]
com variáveis reais x_k,y_k. Para três pontos, use
\[
[o,a,b]=(a_x-o_x)(b_y-o_y)-(a_y-o_y)(b_x-o_x).
\]

Para dois segmentos orientados AB e CD, o cruzamento próprio exige
\[
[A,B,C]\,[A,B,D]<0,\qquad [C,D,A]\,[C,D,B]<0.
\]
Essas quatro condições são estritas em cada configuração finita.

## 3. Expansões para os pares críticos

Para (1,5), os quatro determinantes têm termo constante zero e coeficientes lineares, na ordem
\([P_0,P_1,P_4]), ([P_0,P_1,P_5]), ([P_4,P_5,P_0]), ([P_4,P_5,P_1]):
\[
\begin{aligned}
d_1^{(1)}&=-y_0-y_1+2y_4,\\
d_2^{(1)}&=-y_0-y_1+2y_5,\\
d_3^{(1)}&=-y_4+y_5,\\
d_4^{(1)}&=y_4-y_5.
\end{aligned}
\]
Em particular, d_3^(1)=-d_4^(1). A segunda condição de cruzamento próprio no par (1,5), em primeira ordem, pode ser satisfeita se y_4\ne y_5; a primeira impõe que d_1^(1) e d_2^(1) tenham sinais opostos.

Para (1,6), a expressão é a mesma com y_5 substituído por y_6 nos termos correspondentes:
\[
(-y_0-y_1+2y_5,\;-y_0-y_1+2y_6,\;-y_5+y_6,\;y_5-y_6).
\]

Para (2,5), na ordem ([P_1,P_2,P_4]), ([P_1,P_2,P_5]), ([P_4,P_5,P_1]), ([P_4,P_5,P_2]), os coeficientes lineares são
\[
\boxed{(y_2-y_4,\;y_2-y_5,\;y_4-y_5,\;0).}
\]
O último determinante tem termo constante zero e coeficiente linear identicamente nulo. Portanto a condição correspondente não pode ser decidida por uma análise apenas de primeira ordem. É necessário calcular o termo de segunda ordem (ou usar uma parametrização com escalas distintas, se a ordem de colapso dos vetores assim exigir).

O mesmo fenômeno ocorre para (2,6), com coeficientes
\[
(y_2-y_5,\;y_2-y_6,\;y_5-y_6,\;0).
\]

## 4. Consequência metodológica

A linearização não produziu certificado de inviabilidade. Ela identifica uma obstrução à estratégia simplista de reduzir todos os cruzamentos a um sistema de desigualdades lineares de primeira ordem: os pares (2,5) e (2,6) contêm uma condição que desaparece nessa ordem.

O próximo cálculo correto é expandir esses determinantes até a primeira ordem não nula, incluindo os termos quadráticos das coordenadas e, se necessário, uma escala diferente para os vetores de S5 e S6. Só depois disso faz sentido montar um sistema de sinais completo.

## 5. Subcasos ainda separados

Este cálculo trata apenas do representante em que S7* é não degenerado e S7* está contido em S8*. Não cobre:
- S7*={O}, com S8* não degenerado;
- S7*=S8*={O};
- escalas de colapso distintas para S5, S6 e os desvios angulares.

**Conclusão:** cálculo de primeira ordem auditável, com identificação explícita dos determinantes que exigem segunda ordem. Nenhuma conclusão sobre o valor de A8 ou sobre a realizabilidade do ramo é autorizada por este documento.
