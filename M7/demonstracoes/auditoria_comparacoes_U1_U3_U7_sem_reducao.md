# M=7 — auditoria de comparações adicionais entre limites e raízes

## Objetivo

Testar se os limites superiores das cadeias (U_1,U_3,U_7) produzem implicações novas para os sinais externos, além das já obtidas com (U_4) e (U_2).

Adotamos:
\[
U_1=\frac{bv}{s},\quad
U_3=\frac{b(v-1)}{s-1},\quad
U_7=\frac{a(s-v)+b(v-r)}{s-r},
\]
\[
T_{147}=\frac{vh}{q},\quad
T_{157}=\frac{av}{r},\quad
T_{357}=\frac{(v-1)a}{r-1}.
\]

## 1. Comparação (U_1-T_{147}): implicação redundante

A identidade exata é
\[
\boxed{U_1-T_{147}=-\frac{v}{qs}E_{146}.}
\]
Como (v,q,s>0), se (E_{146}>0), então (U_1<T_{147}). A cadeia C1 exige (c<U_1), logo (c<T_{147}) e (E_{147}>0).

Portanto:
\[
E_{146}>0\Rightarrow E_{147}>0.
\]
É a mesma implicação já obtida usando (U_4); não reduz novamente o conjunto de assinaturas.

## 2. Comparação (U_3-T_{357}): nenhuma nova implicação

A identidade é
\[
\boxed{
U_3-T_{357}
=-\frac{v-1}{(r-1)(s-1)}E_{356}.
}
\]
O termo da cadeia C3 correspondente é (-E_{356}>0), portanto (E_{356}<0). Segue que (U_3-T_{357}>0), isto é, (U_3>T_{357}).

Como a cadeia apenas exige (c<U_3), esse limite superior fica acima da raiz (T_{357}) e não determina de que lado de (T_{357}) está (c). Logo, não se deduz o sinal de (E_{357}).

## 3. Comparação (U_7-T_{157}): nenhuma nova implicação

A identidade é
\[
\boxed{
U_7-T_{157}
=\frac{r-v}{r(r-s)}(-E_{156}).
}
\]
Como (v>r) e (s>r), o fator ((r-v)/(r(r-s))) é positivo. A cadeia C1 exige (-E_{156}>0), então (E_{156}<0) e (U_7>T_{157}).

Novamente, (c<U_7) não força (c<T_{157}). Portanto, não se obtém novo sinal para (E_{157}).

## Conclusão desta rodada

- (U_1) reproduz uma implicação já conhecida.
- (U_3) e (U_7) ficam do lado superior das raízes relevantes por sinais já impostos pelas cadeias; não geram novas eliminações.
- Nenhuma redução adicional da contagem de assinaturas é reivindicada nesta rodada.

As três identidades foram verificadas simbolicamente por expansão exata. O resultado negativo é importante: evita contar como nova uma consequência redundante ou inferir um sinal que as desigualdades não determinam.
