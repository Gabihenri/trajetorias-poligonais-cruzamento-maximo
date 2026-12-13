# M8 — cones de visibilidade dos seis segmentos a partir de P7

## 1. Criterio exato para um segmento

Fixe (P_7) e um segmento (S_i=[P_{i-1},P_i]), com
[
x_i=P_{i-1}-P_7,\qquad y_i=P_i-P_7.
]
Um raio (P_7+\tau w), (	au>0), cruza propriamente (S_i) se e somente se existem (s\in(0,1)), (	au>0) tais que
[
\tau w=(1-s)x_i+sy_i.
]
Logo o conjunto de vetores-direcao admissiveis e
[
\mathcal C_i=\{(1-s)x_i+sy_i:s\in(0,1)\},
]
considerado modulo multiplicacao por escalar positivo.

Se (x_i,y_i) sao nao nulos e nao colineares, as direcoes de (\mathcal C_i) formam o intervalo angular aberto (o setor convexo menor, de amplitude menor que pi) entre (x_i) e (y_i). O setor e aberto porque os extremos corresponderiam aos vertices do segmento, nao a pontos interiores.

## 2. Criterio por determinantes

Escreva ([u,v]=u_xv_y-u_yv_x). Se ([x_i,y_i]>0), uma direcao (w) pertence ao setor aberto exatamente quando
[
[x_i,w]>0,\qquad [w,y_i]>0.
]
Se ([x_i,y_i]<0), as duas desigualdades invertem:
[
[x_i,w]<0,\qquad [w,y_i]<0.
]
Equivalentemente, os dois determinantes devem ter o mesmo sinal de ([x_i,y_i]).

Essas condicoes caracterizam a direcao do raio que encontra o interior do segmento. O parametro radial (	au) e automaticamente positivo porque o ponto de encontro e uma combinacao convexa de (x_i,y_i).

Casos degenerados:
- Se (x_i=0) ou (y_i=0), (P_7) coincide com uma extremidade de (S_i), e o encontro pelo raio nao e interior.
- Se ([x_i,y_i]=0), o segmento e visto de (P_7) numa mesma reta; nao existe cruzamento transversal por um raio com ponto de encontro interior. Direcoes colineares nao servem.

## 3. Condicao conjunta para S8

Para (i=1,\ldots,6), defina (\mathcal I_i(P_7)) como o intervalo angular aberto acima. Uma direcao admissivel para o suporte de (S_8) existe se e somente se
[
\boxed{\bigcap_{i=1}^{6}\mathcal I_i(P_7)\ne\varnothing.}
]
Escolhida uma direcao (w) nessa intersecao, cada segmento tem um unico parametro radial positivo (\tau_i). Todo comprimento
[
r>\max_i\tau_i
]
faz (S_8=[P_7,P_7+rw]) cruzar propriamente os seis segmentos.

Para preservar a ausencia de concorrencia tripla, tambem se excluem as direcoes dos raios (P_7X), onde (X) percorre os cruzamentos ja existentes entre os segmentos (S_1,\ldots,S_7), sempre que esses pontos estejam na semirreta considerada. Ha apenas um conjunto finito de direcoes proibidas. Portanto, se a intersecao dos seis intervalos for nao vazia e aberta, pode-se escolher nela uma direcao fora desse conjunto finito.

## 4. Interpretacao como interseccao de semiplanos homogeneos

Cada intervalo angular pode ser representado por duas desigualdades lineares homogeneas em (w=(w_x,w_y)), com sinais determinados por ([x_i,y_i]). Assim, a existencia de direcao equivale a viabilidade de um sistema de ate doze desigualdades estritas lineares em duas variaveis.

Como a direcao e definida a menos de escala positiva, pode-se intersectar os setores numa carta angular, ou normalizar (w_x=1) ou (w_y=1) quando a carta escolhida nao exclui direcoes candidatas. Nao se deve impor uma carta antes de verificar se a intersecao cruza o eixo excluido.

## 5. Consequencia para a investigacao M8

A analise anterior do cone angular de (v_8=(r,-kr)) e uma carta particular deste problema. O criterio dos cones permite:
1. calcular os seis intervalos diretamente a partir de (P_7);
2. verificar se a direcao-limite (k\to1) pertence ao fecho de todos eles;
3. detectar incompatibilidade antes de calcular os seis parametros radiais;
4. escolher depois (r) suficientemente grande;
5. retirar as direcoes finitas que causariam concorrencia tripla.

Este criterio nao resolve sozinho a existencia de uma sequencia quase otima: ainda e necessario analisar como os seis intervalos se comportam quando os segmentos anteriores degeneram ou se aproximam das quatro direcoes-limite.

## 6. Observacao sobre a direcao angular atual

No ramo em estudo, (w=(1,-k)), (k\to1). A condicao necessaria e que a direcao ((1,-1)) pertença ao fecho de cada um dos seis setores (\mathcal I_i(P_7)). Para cada i, isso equivale a
[
[x_i,(1,-1)]\,[ (1,-1),y_i]\ge0
]
quando ([x_i,y_i]>0), com a desigualdade equivalente apos inverter os sinais quando ([x_i,y_i]<0). A igualdade indica que um extremo do segmento se alinha com a direcao-limite; deve ser mantida como estrato degenerado, nao descartada.

A proxima reducao e escrever essas doze condicoes em termos dos vetores (v_1,\ldots,v_7), e estudar seus sinais no limite angular.
