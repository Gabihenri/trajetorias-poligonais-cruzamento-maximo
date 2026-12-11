# M=8 — esqueleto de incidências no limite: S5*=S6*=O

**Classificação:** descrição rigorosa das incidências-limite sob hipóteses explícitas; não é construção de sequência quase ótima.

## Hipóteses

Considere uma sequência admissível quase ótima compactada, com padrão angular rígido. Suponha o ramo excepcional já obtido:
\[
P_4^*=P_2^*=O,\qquad S_5^*=S_6^* = \{O\}.
\]
Suponha também S1*,S2*,S3*,S4* não degenerados. As direções-limite são:
- S1*,S2*: horizontal;
- S3*,S4*: inclinação +1;
- S7*,S8*: inclinação -1.

Não se supõe inicialmente que S7* ou S8* sejam não degenerados.

## 1. Suportes e vértices

Como S1*,S2* são paralelos, não degenerados e compartilham P1*, seus suportes coincidem. Como P2*=O é extremidade de S2*, o suporte horizontal comum passa por O.

Como S3*,S4* são paralelos, não degenerados e compartilham P3*, seus suportes coincidem. Como P2*=O pertence a S3* e P4*=O pertence a S4*, esse suporte diagonal também passa por O. Assim, após uma escolha de coordenadas, os suportes são:
\[
L_h:y=0,\qquad L_+:y=x.
\]

Pelo cruzamento (5,7), e S5*={O}, temos O∈S7*. Pelo cruzamento (5,8), temos O∈S8*.

S6*={O} implica P5*=P6*=O. Como P7* é extremidade de S7*, ele pertence ao suporte de inclinação -1 por O.

## 2. Caso S7* não degenerado

S7* é o segmento [O,P7*] na reta L_- de inclinação -1. Como S8* tem a mesma direção-limite e compartilha P7*, seus suportes coincidem. Além disso, O∈S8*. Logo S8* contém O e P7*, portanto:
\[
\boxed{S_7^*\subseteq S_8^*.}
\]
A inclusão é como segmentos geométricos fechados; S8* pode estender-se além de O.

## 3. Caso S7* degenerado

Se S7*={P7*}, a incidência O∈S7* força P7*=O. Como S8* começa em P7*, ele começa em O. Se S8* não degenera, é um segmento na reta L_- com extremidade O; se degenera, também é {O}.

Portanto, em ambos os casos, S8* contém O.

## 4. Todos os cruzamentos entre {S1,...,S4} e {S7,S8}

Sob as hipóteses de não degenerescência dos quatro primeiros segmentos, os suportes de S1*,S2* são L_h e os de S3*,S4* são L_+. Os suportes de S7*,S8* passam por O e têm direção L_- quando não degenerados.

As interseções dos suportes relevantes são:
- L_h∩L_-=O;
- L_+∩L_-=O.

Como O pertence a S7* e S8*, e também pertence a S2*, S3* e S4*, os cruzamentos-limite dos pares (1,7),(1,8),(2,7),(2,8),(3,7),(3,8),(4,7),(4,8) são todos compatíveis com O, desde que O∈S1*.

A incidência O∈S1* já é imposta, por exemplo, pelo cruzamento (1,3), pois os suportes de S1* e S3* se intersectam unicamente em O. Assim, nenhum desses oito pares cria nova incompatibilidade de incidência no limite.

## 5. O que está efetivamente forçado

Com S1*,S2*,S3*,S4* não degenerados:
- O∈S1* pelo par (1,3);
- O∈S2* por ser P2*;
- O∈S3* por ser P2*;
- O∈S4* por ser P4*;
- O∈S7* e O∈S8* pelos pares (5,7),(5,8);
- S5*=S6*={O}.

Além disso, como S1* e S2* estão no mesmo suporte e P2*=O∈S1*, o segmento S2*=[P1*,O] está contido em S1*=[P0*,P1*]. E como S3*=[O,P3*] e S4*=[P3*,O], temos:
\[
\boxed{S_3^*=S_4^*}
\]
como segmentos geométricos, percorridos em sentidos opostos.

## 6. Limite lógico

Esse esqueleto é geometricamente consistente como conjunto de segmentos-limite e satisfaz as incidências de cruzamento por pontos que podem ser extremidades. Não prova que exista uma sequência de trajetórias finitas admissíveis aproximando-o: ainda seria necessário construir perturbações simultâneas que mantenham todos os cruzamentos próprios, distintos e sem concorrências triplas.

Também não prova impossibilidade. A admissibilidade é uma condição nas configurações finitas, e coincidências ou sobreposições podem surgir apenas no limite.

**Conclusão:** os argumentos de incidência por fechamento, isoladamente, chegaram a um esqueleto degenerado compatível. A próxima etapa precisa ser uma análise de perturbação orientada (sinais dos determinantes e parâmetros dos cruzamentos), ou um lema quantitativo que impeça a aproximação desse esqueleto.
