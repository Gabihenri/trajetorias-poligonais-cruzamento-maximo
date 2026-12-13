# M8 — lema de perspectividade entre S1 e S4 induzida pelo vértice P7

## 1. Configuracao

Os segmentos S1 e S4 nao sao paralelos no regime limite considerado (suas direcoes-limite sao horizontal e diagonal). Seja
[
O=S_1\cap S_4
]
a intersecao de suas retas-suporte. Para cada n suficientemente grande, denote por
[
X_7=S_1\cap S_7,\quad X_8=S_1\cap S_8,
]
[
Y_7=S_4\cap S_7,\quad Y_8=S_4\cap S_8.
]
As quatro intersecoes existem e sao unicas porque os cruzamentos proprios correspondentes sao exigidos. Como S7 e S8 compartilham o vertice P7, os pontos X7,Y7,P7 sao colineares, assim como X8,Y8,P7.

## 2. Coordenadas afins adaptadas

Escolha coordenadas afins com O=(0,0), reta-suporte de S1 como eixo x e reta-suporte de S4 como eixo y. Escreva
[
P_7=(u,v),\quad X_j=(x_j,0),\quad Y_j=(0,y_j),\quad j=7,8.
]
A colinearidade de P7,Xj,Yj equivale a
[
\frac{x_j}{u}+\frac{y_j}{v}=1
]
quando uv nao e zero. Portanto:
[
oxed{y_j=v\left(1-\frac{x_j}{u}\right).}
]
Subtraindo as duas relacoes:
[
oxed{y_8-y_7=-\frac vu(x_8-x_7).}
]

## 3. Consequencias rigorosas

Como os cruzamentos em S1 sao distintos, (x_7\ne x_8). A formula implica (y_7\ne y_8), coerente com a nao concorrencia tripla em S4. Mais fortemente, a correspondencia (x\mapsto y) e uma funcao afim estritamente monotona:
- se (uv>0), a ordem dos pares (X_7,X_8) e (Y_7,Y_8) e invertida;
- se (uv<0), a ordem e preservada.

Aqui a afirmacao sobre ordem usa as coordenadas orientadas escolhidas nos dois eixos; inverter a orientacao de um eixo troca a descricao, mas nao a identidade assinada.

## 4. Interpretacao geometrica

A relacao nao e uma nova hipotese: decorre apenas de S7 e S8 passarem pelo mesmo ponto P7. Ela conecta os parametros de cruzamento sobre S1 e S4 e pode ser usada para eliminar as coordenadas de P7 quando os quatro pontos de intersecao forem expressos nos respectivos parametros.

Importante: (P_7) e o vertice comum de S7 e S8, nao necessariamente a intersecao das retas-suporte de S7 e S8 (elas se encontram em P7, pois ambos segmentos contem P7). A formula acima pressupoe (P_7\notin S_1\cup S_4), equivalente a (u v\ne0). Se P7 estiver em uma das retas-suporte, o caso deve ser separado; os cruzamentos proprios e a ausencia de concorrencia tripla frequentemente o excluem, mas isso precisa ser demonstrado no ramo analisado.

## 5. Proximo passo

Substituir (x_7,x_8,y_7,y_8) pelos parametros de intersecao calculados a partir de (sigma_{17},\tau_{17},\sigma_{18},\tau_{18}) e dos parametros correspondentes em S4. A identidade de perspectividade deve produzir uma equacao entre os parametros, sem assumir ordem nao provada.
