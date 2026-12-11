# M=8 — auditoria dos cruzamentos adicionais no ramo S5*=0

**Classificação:** auditoria de redundância geométrica sob hipóteses explícitas. Os pares examinados não excluem o ramo.

## Hipóteses

Considere uma sequência admissível quase ótima, compactada e com direções-limite rígidas. Suponha:
- S5*={P4*};
- S1*, S2*, S7*, S8* não degenerados;
- S4* não degenerado;
- S6* não degenerado quando se examina o par (4,6).

As direções-limite são: S1*,S2* horizontais; S4* tem inclinação +1; S7*,S8* têm inclinação -1; S6* é vertical.

Como S1*,S2* são paralelos e compartilham P1*, seus suportes coincidem. Como S7*,S8* são paralelos e compartilham P7*, seus suportes coincidem. Os cruzamentos (5,7),(5,8), usando S5*={P4*}, dão P4* em ambos os segmentos S7*,S8*.

Escolha P2*=(0,0), suporte horizontal y=0 e suporte de S4* dado por y=x. Escreva P4*=(d,d), d≠0. Então o suporte comum de S7*,S8* é x+y=2d.

Do cruzamento (2,7), já demonstrado, obtemos T=(2d,0)∈S2*. Do cruzamento (1,3), sob não degenerescência de S3*,S4*, já se obteve S2*⊆S1*.

## 1. Cruzamentos (1,7), (1,8) e (2,8)

Os suportes horizontais e diagonais se intersectam unicamente em T=(2d,0). Portanto, os pontos de cruzamento finitos dos pares (1,7), (1,8) e (2,8) convergem todos a T.

- (1,7): exige T∈S1*. Isso já decorre de T∈S2* e S2*⊆S1*.
- (1,8): produz exatamente a mesma incidência T∈S1*.
- (2,8): exige T∈S2*, que já é a condição obtida do par (2,7).

Logo, esses três pares não acrescentam nova desigualdade nem contradição sob as hipóteses acima. A coincidência dos pontos-limite não viola a admissibilidade finita: os cruzamentos podem ser distintos em cada configuração e coalescer apenas no limite.

## 2. Cruzamento (4,6)

Como S6* começa em P5*=P4* e tem direção vertical, seu suporte encontra o suporte y=x de S4* em P4*. O cruzamento obrigatório (4,6), quando ambos os segmentos-limite são não degenerados, só pode convergir a P4*. Mas P4* é extremidade de S4* e, por definição, pertence a S6* como extremidade inicial.

Assim, o par (4,6) é compatível com o ramo. Ele não força que P4* esteja no interior de S6*; a incidência de extremidade é suficiente para o limite de cruzamentos próprios finitos.

## 3. Cruzamento (4,7)

Os suportes de S4* e S7* têm interseção única P4*. O ponto P4* pertence a S4* como extremidade e a S7* pelo cruzamento (5,7), já usado no ramo. Portanto, (4,7) também é compatível e não acrescenta condição.

O mesmo raciocínio vale para (4,8), pois P4*∈S8* pelo par (5,8).

## 4. O que esta auditoria realmente conclui

Sob as hipóteses declaradas, os pares (1,7), (1,8), (2,8), (4,6), (4,7) e (4,8) são satisfeitos no limite por pontos de interseção já impostos:
- T=(2d,0), para os três primeiros;
- P4*, para os três últimos.

Portanto, não se obtém contradição adicional combinando esses pares com (1,3), (2,7), (5,7) e (5,8). Isso não prova que exista uma sequência admissível realizando o ramo: as posições e orientações dos segmentos ainda precisam satisfazer simultaneamente todos os demais cruzamentos, em particular os pares envolvendo S3 e os segmentos finais.

**Próxima frente:** examinar as incidências dos pares (3,5), (3,6), (3,8), (4,5), (6,8) e as condições de orientação dos segmentos, separando os casos de degeneração de S3*, S6*, S7* ou S8*. Não converter compatibilidade no limite em prova de realizabilidade.
