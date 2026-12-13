# M8 — auditoria e retirada da falsa restricao determinantal de perspectividade

## 1. Afirmacao anterior a corrigir

No arquivo `M8/eliminacao_P7_condicao_determinantal_perspectividade.md), foi proposta como condicao necessaria
[
x_7y_8-x_8y_7\ne0.
]
Essa afirmacao e incorreta.

## 2. Geometria correta

Nas coordenadas adaptadas, temos
[
X_j=(x_j,0),\quad Y_j=(0,y_j).
]
As retas (X_7Y_7) e (X_8Y_8) sao os suportes de S7 e S8. Como S7 e S8 compartilham o vertice P7, ambas passam por P7.

Quando as coordenadas sao nao nulas, a equacao da reta XjYj e
[
\frac{x}{x_j}+\frac{y}{y_j}=1.
]
O determinante do sistema dessas duas retas e proporcional a
[
x_7y_8-x_8y_7.
]
Se esse valor e nao nulo, as retas tem intersecao unica. Se e zero, as retas sao paralelas ou coincidentes. Como ambas contem o ponto finito P7, nao podem ser paralelas distintas; nesse caso, coincidem.

Logo, determinante zero e perfeitamente compativel com a existencia do vertice comum P7. Nao se pode exigir determinante nao nulo.

## 3. A reducao e tautologica

A condicao de que os suportes de S7 e S8 passam por P7 ja esta incorporada na definicao da trajetoria: S7=P6P7 e S8=P7P8. Os pontos X7,Y7 e X8,Y8 sao intersecoes desses suportes com os suportes de S1 e S4. A perspectividade nao produz uma restricao independente sobre as variaveis; apenas reexpressa a incidencia ja existente.

Assim, nao ha desigualdade nova a combinar com os parametros de cruzamento. A secao anterior deve ser considerada retirada como ferramenta de eliminacao.

## 4. Consequencia para o estudo

- Nao usar (x_7y_8-x_8y_7\ne0) como hipotese ou consequencia.
- Nao alegar que a perspectividade elimina coordenadas ou restringe adicionalmente o ramo p>0.
- Manter as formulas individuais de cruzamento S1×S7, S1×S8, S4×S7 e S4×S8, que continuam validas.
- A eliminacao do ramo p>0 continua em aberto.

## 5. Proximo caminho

Abandonar a perspectividade como lema independente e voltar ao sistema de desigualdades de parametros. Um alvo concreto e combinar os cruzamentos em S4 (S4×S7 e S4×S8) com a separacao dos respectivos pontos em S4 e com as restricoes de cruzamento em S1, sem impor uma ordem dos pontos que nao tenha sido demonstrada.
