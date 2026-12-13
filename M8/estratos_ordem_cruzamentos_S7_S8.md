# M8 — ordem dos cruzamentos interiores em S7 e S8

## 1. Parametros afins

Para cada segmento Sj, denote por \(\lambda_{ij}\in(0,1)\) o parametro do ponto \(S_i\cap S_j\), medido a partir do inicio de Sj. Em particular:
- \(\lambda_{17}\): ponto S1∩S7, medido em S7;
- \(\lambda_{47}\): ponto S4∩S7, medido em S7;
- \(\lambda_{18}\): ponto S1∩S8, medido em S8;
- \(\lambda_{48}\): ponto S4∩S8, medido em S8.

Admissibilidade e nao concorrencia tripla implicam
\[
0<\lambda_{17},\lambda_{47},\lambda_{18},\lambda_{48}<1,
\]
\[
\lambda_{17}\ne\lambda_{47},\qquad
\lambda_{18}\ne\lambda_{48}.
\]

## 2. Quatro estratos de ordem

Cada segmento admite duas ordens possiveis para os seus dois cruzamentos:
\[
\lambda_{17}<\lambda_{47}
\quad\text{ou}\quad
\lambda_{47}<\lambda_{17},
\]
\[
\lambda_{18}<\lambda_{48}
\quad\text{ou}\quad
\lambda_{48}<\lambda_{18}.
\]
Portanto, a analise dos segmentos finais deve ser separada em quatro estratos. Nenhuma ordem relativa entre S7 e S8 decorre apenas da admissibilidade.

## 3. Consequencia vetorial

Escrevendo
\[
X_7=P_6+\lambda_{17}v_7,\quad
Y_7=P_6+\lambda_{47}v_7,
\]
\[
X_8=P_7+\lambda_{18}v_8,\quad
Y_8=P_7+\lambda_{48}v_8,
\]
obtemos
\[
Y_7-X_7=(\lambda_{47}-\lambda_{17})v_7,
\]
\[
Y_8-X_8=(\lambda_{48}-\lambda_{18})v_8.
\]
Assim, o sinal de cada diferenca de parametros registra a orientacao relativa dos dois cruzamentos sobre o respectivo segmento.

Como Xj pertence a S1 e Yj pertence a S4, estas diferencas tambem conectam os deslocamentos sobre os dois suportes fixos. Contudo, nao ha ainda uma relacao de sinal entre os dois segmentos sem uma informacao adicional sobre a posicao de P7 e as orientacoes de v7,v8.

## 4. O que nao se pode inferir

- Nao se pode afirmar que os cruzamentos com S1 precedem os cruzamentos com S4.
- Nao se pode inferir que os sinais de \(\lambda_{47}-\lambda_{17}\) e \(\lambda_{48}-\lambda_{18}\) sejam iguais ou opostos.
- A condicao \(\lambda_{17}\ne\lambda_{47}\) e \(\lambda_{18}\ne\lambda_{48}\) expressa apenas a ausencia de concorrencia tripla com S1 e S4 no mesmo segmento.

## 5. Proximo passo

Usar as quatro escolhas de ordem como estratos combinatorios e combinar cada uma com as expressoes exatas dos parametros de S1×S7, S1×S8, S4×S7 e S4×S8. Eliminar primeiro os casos contraditos por sinais; nao presumir uma ordem geometrica global.
