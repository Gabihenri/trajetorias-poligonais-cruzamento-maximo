# M=8 — caso excepcional P4*=P2*: degeneração forçada de S6*

**Classificação:** lema rigoroso sob compactação e rigidez angular-limite.

## Hipóteses

Considere uma sequência admissível quase ótima com vértices convergentes após normalização, no padrão angular rígido:
- S5*={P4*};
- P4*=P2*;
- direção-limite de S6* vertical;
- direção-limite de S7* com inclinação -1;
- cruzamento próprio obrigatório do par (5,7) em cada configuração finita.

Não se supõe que S7* seja não degenerado.

## 1. Incidência P2*∈S7*

Seja X_n o ponto de cruzamento de S5_n com S7_n. Como X_n∈S5_n e S5_n converge ao singleton {P4*}={P2*}, temos X_n→P2*. Como X_n∈S7_n e os segmentos S7_n convergem ao segmento fechado S7*, segue:
\[
\boxed{P_2^*\in S_7^*.}
\]

## 2. O vértice P6* é P2*

Pelo padrão angular rígido, S6* tem direção vertical e começa em P5*=P4*=P2*. Portanto P6* pertence à reta vertical L_v que passa por P2*.

Além disso, P6* é uma extremidade de S7*, logo P6*∈S7*. Como P2*∈S7*, há dois casos:

- Se S7* não é degenerado, seu suporte é a reta de inclinação -1 que passa por P2*. Essa reta intersecta L_v unicamente em P2*. Portanto P6*=P2*.
- Se S7* é degenerado, então S7*={P6*}. Como P2*∈S7*, também P6*=P2*.

Em ambos os casos:
\[
\boxed{P_6^*=P_2^*=P_5^*,\qquad S_6^*=\{P_2^*\}.}
\]

Assim, S6* necessariamente degenera. A conclusão não depende da não degenerescência de S7*.

## 3. Incidência adicional em S8*

O cruzamento obrigatório (5,8), pelo mesmo argumento de fechamento, dá P2*∈S8*. Como P7* é extremidade inicial de S8*, temos P7*∈S8* também.

Se S7* for não degenerado, então P7*≠P2* e ambos pertencem a S8*. Como S8* é um segmento fechado, ele contém [P2*,P7*]. Mas S7*=[P2*,P7*], logo:
\[
\boxed{S_7^*\subseteq S_8^*}
\]
como segmentos geométricos. Há sobreposição positiva entre os segmentos consecutivos S7* e S8* no limite.

Se S7* degenera, então P7*=P2* e a incidência P2*∈S8* coincide com a extremidade P7*; este argumento não produz sobreposição positiva.

## 4. Alcance e ressalvas

O lema prova que, no ramo S5*=0 com P4*=P2*, o segmento S6* não pode permanecer não degenerado. Portanto qualquer tentativa de excluir o ramo precisa tratar o subcaso degenerado S6*=0; não é válido assumir que S6* tem comprimento positivo no limite.

Se S7* também for não degenerado, os cruzamentos (5,7) e (5,8) forçam sobreposição positiva de S7* e S8* no limite. Isso ainda não contradiz admissibilidade das configurações finitas: segmentos consecutivos podem aproximar-se de colinearidade e sobreposição.

**Status:** degeneração de S6* provada. O subcaso S6*=0 permanece em aberto; o lema não prova realizabilidade nem impossibilidade do ramo completo.
