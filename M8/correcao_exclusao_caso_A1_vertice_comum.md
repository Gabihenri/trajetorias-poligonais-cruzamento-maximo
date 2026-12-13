# M8 — Correção e exclusão do Caso A1

## Resultado

O Caso A1 é impossível. Aqui:
- Caso A: S1* e S2* não degenerados, mesma orientação;
- S4*={P3*};
- S5* não degenerado.

A prova usa a cadeia de incidências já estabelecida e, crucialmente, o fato de S5* e S6* compartilharem o vértice P5*.

## Incidências já demonstradas

1. Como S5* é não degenerado, S5* contém P1* pela incidência com S1 e S2. Sua direção-limite é vertical.
2. S4*={P3*} e S4 cruza S7 e S8; logo P3*∈S7* e P3*∈S8*.
3. Se S7* ou S8* fosse não degenerado, sua direção-limite seria 3pi/4 e, pela incidência com S1 e S2, seu suporte passaria por P1*. A interseção desse suporte com a reta vertical de S5* força P3*=P1*, que contradiz a não degeneração de S2*. Portanto S7*={P6*} e S8*={P7*}.
4. Como S5 cruza S7 e S8, o lema de incidência degenerada dá P7*∈S5*.
5. Como S4 cruza S6, P3*∈S6*. Como S6 cruza S8, P7*∈S6*.
6. P3*≠P7*: caso contrário P4*=P3*=P7*=P6*=P5*, o que degeneraria S5*, contra a hipótese.

Portanto P3* e P7* são dois pontos distintos pertencentes a ambos S5* e S6*.

## Contradição usando o vértice comum

Os segmentos são
[
S_5^*=[P_4^*,P_5^*]=[P_3^*,P_5^*],
\qquad
S_6^*=[P_5^*,P_6^*]=[P_5^*,P_7^*].
]
Como S5* e S6* têm direção-limite pi/2, ambos estão na mesma reta vertical.

Escolha uma coordenada afim orientada nessa reta, com P3*=0 e P7*=1.

A condição P7*∈S5*=[0,p5] implica p5≥1.

A condição P3*∈S6*=[p5,1] implica p5≤0.

Contradição.

Logo o Caso A1 não pode ocorrer.

## Correção do registro anterior

O arquivo anterior descreveu corretamente a existência de incidências comuns, mas concluiu apenas que havia sobreposição-limite positiva e tratou-a como potencialmente permitida. A informação do vértice comum P5* mostra que a sobreposição não é geometricamente realizável: os dois segmentos consecutivos precisariam ter P5* simultaneamente além de P7* e aquém de P3*.

Este arquivo registra a conclusão corrigida. O resultado exclui apenas o Caso A1; não elimina o subcaso S4* e S5* ambos degenerados, o Caso A2, nem o Caso B.
