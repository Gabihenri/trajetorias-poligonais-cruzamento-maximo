# M8 — lema de separação vertical das alturas de cruzamento

## Hipóteses

No ramo não degenerado considerado, (q_j>0), (r_j>0), e
[
s_j=q_jr_j.
]
Para (r_j\ne r_k), a altura da interseção dos suportes de (S_j,S_k) é
[
H_{jk}=\frac{q_jr_j-q_kr_k}{r_j-r_k}.
]

## Lema

Para quaisquer índices (j,k) com (r_j,r_k>0) e (r_j\ne r_k):
[
H_{jk}-q_j=\frac{r_k(q_j-q_k)}{r_j-r_k},
\qquad
H_{jk}-q_k=\frac{r_j(q_j-q_k)}{r_j-r_k}.
]
As duas diferenças têm o mesmo sinal. Consequentemente:
- se (q_j=q_k), então (H_{jk}=q_j=q_k);
- se (q_j\ne q_k), então
[
H_{jk}<\min(q_j,q_k)
\quad\text{ou}\quad
H_{jk}>\max(q_j,q_k).
]
Em particular, (H_{jk}) nunca fica estritamente entre (q_j) e (q_k).

### Prova

As identidades seguem por subtração direta:
[
\frac{q_jr_j-q_kr_k}{r_j-r_k}-q_j
=\frac{r_k(q_j-q_k)}{r_j-r_k},
]
e analogamente para (q_k). Como (r_j,r_k) são positivos, os sinais das duas expressões são iguais ao sinal de ((q_j-q_k)/(r_j-r_k)). Se (q_j=q_k), a fórmula dá (H_{jk}=q_j). Caso contrário, ambas as diferenças são estritamente positivas ou ambas estritamente negativas. QED.

## Consequência para os seis cruzamentos finais

Cada (q_j) é a altura do ponto interior (Y_j) no segmento (S_j). Portanto, (q_j) pertence estritamente ao intervalo vertical (I_j). Se (S_j,S_k) se cruzam propriamente, então
[
H_{jk}\in I_j\cap I_k.
]
Pelo lema, para (q_j\ne q_k), esse cruzamento ocorre necessariamente:
1. abaixo dos dois pontos interiores, (H_{jk}<\min(q_j,q_k)); ou
2. acima dos dois pontos interiores, (H_{jk}>\max(q_j,q_k)).

Aplicável aos pares ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8)).

## Limite da conclusão

O lema não determina qual dos dois ramos ocorre, nem prova incompatibilidade do sistema. A condição de cruzamento ainda exige que (H_{jk}) esteja dentro dos intervalos completos (I_j,I_k). O caso (r_j=r_k) permanece separado: suportes paralelos distintos não se cruzam e suportes coincidentes não fornecem cruzamento próprio.

## Próximo passo

Acoplar a disjunção acima às posições dos extremos compartilhados (H_{j-1},H_j). Para cada par, testar os dois ramos (cruzamento abaixo ou acima dos pontos interiores), sem impor uma ordem global não demonstrada.
