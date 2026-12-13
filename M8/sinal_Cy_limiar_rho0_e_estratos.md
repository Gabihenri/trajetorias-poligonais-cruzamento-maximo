# M8 — sinal exato parcial de Cy e separacao dos regimes centrais

## 1. Identidade central

Das identidades exatas do nucleo:
[
d(1-eb)=f(1-b),\quad 0<d<1,
]
segue:
[
B=\frac{1-eb}{f}=\frac{1-b}{d}>1-b.
]
Defina sem reutilizar a notacao antiga:
[
N_0=1-b-B.
]
Entao:
[
\boxed{N_0<0.}
]
Atenção: (N_0) nao e o numerador chamado N no arquivo do cruzamento (1,4); sao expressoes distintas. Para evitar colisao, usar N0 daqui em diante.

## 2. Limiar exato de Cy

[
C_y=N_0+\rho X.
]
Defina
[
\rho_0=\frac{-N_0}{X}
=\frac{B-(1-b)}{X}
=\frac{(1-b)(1-d)}{dX}>0.
]
Entao:
- (C_y<0) se (0<\rho<\rho_0);
- (C_y=0) se (\rho=\rho_0);
- (C_y>0) se (\rho>\rho_0).

O limite superior previamente obtido (\rho<b/(1-a)) nao decide sozinho em qual desses regimes estamos. A compatibilidade entre o limiar e essa cota exige comparar
[
\frac{(1-b)(1-d)}{dX}
\quad\hbox{com}\quad
\frac b{1-a}.
]
Nao assumir uma ordem sem outra desigualdade central.

## 3. Consequencia para H17

Como
[
H_{17}=L(h+A)-pC_y,
\quad L>0,\ h+A>0,\ p>0,
]
se (C_y\le0), entao
[
\boxed{H_{17}>0.}
]
Logo, nesse regime, (K_{47}>0) (pois o sinal de d4 e o de K47, e d4 tem sinal de H17*K47; a identidade gamma isolada usa K47 nao nulo) e a condicao isolada de gamma47 decorre da relacao (g_4>H_{17}>0). Mais precisamente, a identidade (H_{17}<g_4) garante (g_4>0).

Se (C_y>0), o sinal de H17 permanece dependente da comparacao
[
L(h+A)\quad\hbox{versus}\quad pC_y.
]

## 4. Consequencia para K-f1

A identidade correta e
[
K-f_1=b(h+A)+aC_y.
]
Assim:
- se (C_y\ge0), entao (K-f_1>0);
- se (C_y<0), o sinal depende da comparacao
[
b(h+A)\quad\hbox{versus}\quad a(-C_y).
]

Portanto o regime (C_y\ge0) garante automaticamente (f_1<K), uma das margens de (0<lambda17<1) em r=0; nao garante a desigualdade completa para r>0.

## 5. Resultado e proximo passo

O dominio central se divide em tres estratos (C_y<0), (C_y=0), (C_y>0), com limiar explicito (\rho_0). A faixa (C_y\ge0) garante (K-f_1>0); a faixa (C_y\le0) garante (H_{17}>0) e, por (H_{17}<g_4), (g_4>0).

Ainda nao ha eliminacao do bloco S7. O proximo passo e comparar (\rho_0) com as cotas superiores e inferiores de rho derivadas dos cruzamentos (1,5), (1,6), (2,4), (2,5), e usar o resultado para decidir quais estratos sao realmente possiveis.
