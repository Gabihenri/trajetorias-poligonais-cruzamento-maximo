# M8 — eliminacao parcial de P7 pela condicao de perspectividade

## 1. Coordenadas adaptadas

Seja O a intersecao das retas-suporte de S1 e S4. Como as direcoes-limite desses segmentos sao distintas, podemos usar coordenadas afins com
[
O=(0,0),\quad \ell_1:\ y=0,\quad \ell_4:\ x=0.
]
Escrevemos
[
X_7=(x_7,0),\ X_8=(x_8,0),\
Y_7=(0,y_7),\ Y_8=(0,y_8),
]
onde Xj=S1∩Sj e Yj=S4∩Sj, para j=7,8.

Os segmentos S7 e S8 compartilham o vertice P7. Logo, as retas X7Y7 e X8Y8 passam por P7.

## 2. Eliminacao do ponto P7

A reta que passa por Xj e Yj tem equacao
[
\frac{x}{x_j}+\frac{y}{y_j}=1
]
quando xj,yj sao nao nulos. A intersecao das duas retas e finita e unica se, e somente se, o determinante do sistema para (x,y) nao se anula:
[
\boxed{x_7y_8-x_8y_7\ne0.}
]
Se esse determinante fosse zero, as duas retas seriam paralelas ou coincidentes; em qualquer dos casos nao haveria um unico ponto finito comum determinado por elas. Como ambas contem P7, e as retas X7Y7 e X8Y8 nao podem ser paralelas distintas, a igualdade zero corresponderia a coincidencia das duas retas.

A condicao tambem pode ser escrita como
[
\boxed{\frac{x_7}{y_7}\ne\frac{x_8}{y_8}}
]
quando os denominadores sao nao nulos.

## 3. Ligacao com os parametros dos cruzamentos

Sejam A0,A1 os extremos de S1 e B0,B1 os extremos de S4. Nas coordenadas adaptadas, escreva
[
A_i=(\alpha_i,0),\qquad B_i=(0,\beta_i).
]
Como Xj esta em S1 e Yj em S4,
[
x_j=\alpha_0+\sigma_{1j}(\alpha_1-\alpha_0),
]
[
y_j=\beta_0+\tau_{4j}(\beta_1-\beta_0).
]
Aqui \sigma_{1j} e \tau_{4j} sao os parametros afins medidos a partir dos primeiros extremos dos respectivos segmentos. A condicao eliminada fica:
[
\boxed{
[\alpha_0+\sigma_{17}(\alpha_1-\alpha_0)]
[\beta_0+\tau_{48}(\beta_1-\beta_0)]
\ne
[\alpha_0+\sigma_{18}(\alpha_1-\alpha_0)]
[\beta_0+\tau_{47}(\beta_1-\beta_0)].
}
]
A ordem dos indices em \tau deve seguir Y7=S4∩S7 e Y8=S4∩S8; portanto a expressao acima foi escrita com \tau_{47} associado a y7 e \tau_{48} associado a y8.

## 4. Limite da reducao

A desigualdade e uma condicao de nao degenerescencia da perspectividade. Ela nao contradiz, por si so, a admissibilidade: quatro pontos distintos em dois eixos podem definir duas retas concorrentes em um ponto finito.

Tambem e necessario cuidado com o caso em que algum Xj ou Yj coincide com O. A forma determinantal continua valida sem dividir por coordenadas; a equacao em razoes nao deve ser usada nesses casos.

## 5. Proximo passo

Substituir as expressoes exatas dos parametros \sigma_{17},\sigma_{18},\tau_{47},\tau_{48} e examinar se a condicao determinantal, junto das quatro condicoes de cruzamento proprio e da nao concorrencia, gera uma desigualdade incompatível. Ate essa eliminacao ser feita, o ramo p>0 permanece aberto.
