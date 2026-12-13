# M8 — Caso A1: sobreposição-limite positiva entre S5* e S6*

## Hipóteses herdadas

No Caso A:
- S1* e S2* são não degenerados e têm a mesma orientação;
- S4*={P3*};
- S5* é não degenerado.

Resultado já provado: S7*={P6*} e S8*={P7*}.

## Lema: incidência de segmento que colapsa

Se S_n converge ao ponto Q e S_n cruza propriamente T_n, com T_n convergindo a T, então Q pertence a T. A prova segue escolhendo os pontos de cruzamento X_n: como X_n∈S_n, temos X_n→Q; como X_n∈T_n e os extremos de T_n convergem, Q∈T.

## Proposição

Sob as hipóteses acima:
1. P7* pertence a S5*;
2. P3* e P7* pertencem a S6*;
3. P3*≠P7*;
4. S5* e S6* têm o mesmo suporte vertical e se sobrepõem em um segmento de comprimento positivo.

### Prova

Como S5 cruza S7 e S8, e ambos os segmentos-limite são o ponto P7*, o lema dá P7*∈S5*. Também P1*∈S5*, pelo lema de incidência aplicado aos cruzamentos de S5 com S1 e S2. A direção-limite de S5 é pi/2.

Como S4 cruza S6 e S4*={P3*}, o lema dá P3*∈S6*. Como S6 cruza S8 e S8*={P7*}, o lema também dá P7*∈S6*.

Se P3*=P7*, então P4*=P3* e P5*=P6*=P7* (pois S7*={P6*} e S8*={P7*}). Assim P4*=P5*, isto é, S5* seria degenerado, contradição. Logo P3*≠P7*.

Os pontos P3* e P7* pertencem a S5* e a S6*. Como ambos são não coincidentes, cada um dos dois segmentos-limite contém o segmento fechado [P3*,P7*]. Os suportes são a reta vertical, pois as direções-limite de S5 e S6 são pi/2. Portanto:
[
[P_3^*,P_7^*]\subseteq S_5^*\cap S_6^*,
qquad |P_3^*P_7^*|>0.
]

## Interpretação correta

S5 e S6 são consecutivos. A admissibilidade das trajetórias finitas proíbe sobreposições colineares de segmentos, mas uma sequência de segmentos não colineares pode convergir a dois segmentos consecutivos sobrepostos. Portanto, a sobreposição no limite não é, por si só, uma contradição.

O resultado exige que a aproximação finita evite essa sobreposição por perturbações angulares e posicionais compatíveis simultaneamente com todos os cruzamentos obrigatórios. Essa é a próxima obstrução a estudar.

## Limite do resultado

Não foi provado que esse subcaso é impossível. A proposição é uma consequência necessária da cadeia de incidências no Caso A1.
