# M=8 — ramo S5*=0: os cruzamentos (3,5) e (1,4) forçam P4*=P2*

**Classificação:** lema condicional rigoroso; elimina o subcaso P4*≠P2*.

## Hipóteses

Considere uma sequência admissível quase ótima, com vértices convergentes após normalização e direções-limite rígidas. Suponha:
- S5*={P4*};
- S1*, S2*, S3* e S4* não degenerados;
- S1*,S2* têm direção horizontal;
- S3*,S4* têm direção de inclinação +1.

Não se supõe nada sobre a não degenerescência de S6*, S7* ou S8*.

## 1. O cruzamento (3,5) força P4* em S3*

Em cada configuração finita, S3 e S5 são não consecutivos e cruzam propriamente. Seja X_n o ponto de cruzamento. Como X_n∈S5_n e S5_n converge ao singleton {P4*}, temos X_n→P4*. Como X_n∈S3_n e os segmentos S3_n convergem ao segmento fechado S3*, segue pelo fechamento que:
\[
\boxed{P_4^*\in S_3^*.}
\]

Escreva S3*=[P2*,P3*]. Como S3* não é degenerado, P2*≠P3*.

## 2. Os suportes de S1*,S2* e de S3*,S4*

S1*,S2* são paralelos, não degenerados e compartilham P1*. Logo seus suportes coincidem. Analogamente, S3*,S4* são paralelos, não degenerados e compartilham P3*, logo seus suportes coincidem.

Os suportes horizontal e diagonal se intersectam unicamente em P2*, pois P2* pertence aos dois suportes: é extremidade de S2* e extremidade de S3*.

## 3. O cruzamento obrigatório (1,4)

S1 e S4 são não consecutivos e cruzam propriamente em cada configuração finita. Seus suportes convergem a duas retas não paralelas, cuja interseção única é P2*. Portanto os pontos de cruzamento convergem a P2*. Pelo fechamento dos segmentos:
\[
\boxed{P_2^*\in S_4^*.}
\]

Mas S4*=[P3*,P4*], enquanto P4*∈S3*=[P2*,P3*]. Em uma coordenada afim sobre a reta comum, tome P2*=0 e P3*=c≠0. A pertença P4*∈[0,c] escreve P4*=d com d entre 0 e c. A condição 0∈[c,d] só é possível se d=0. Consequentemente:
\[
\boxed{P_4^*=P_2^*.}
\]

## 4. Consequência e alcance

Sob as hipóteses acima, o ramo S5*=0 não pode ter P4*≠P2*. O único caso restante neste subramo é:
- S5*={P2*};
- S4*=[P3*,P2*] e S3*=[P2*,P3*], portanto S3* e S4* coincidem como segmentos geométricos, percorridos em sentidos opostos.

Isso é uma sobreposição-limite de segmentos consecutivos, não uma contradição automática com admissibilidade em cada configuração finita.

O lema não exclui os casos em que S1*, S2*, S3* ou S4* degeneram. Também não prova que o caso excepcional seja realizável.

## Conclusão

A combinação dos pares (3,5) e (1,4), junto com a rigidez angular e a não degenerescência de S1*–S4*, força a coincidência dos segmentos-limite S3* e S4* e, em particular, P4*=P2*. O ramo com P4*≠P2* fica excluído sob essas hipóteses.
