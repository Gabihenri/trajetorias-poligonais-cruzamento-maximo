# Estrutura assintótica da testemunha quase ótima M6

**Data:** 11/12/2026  
**Classificação:** diagnóstico geométrico exato da testemunha racional; ansatz assintótico conjectural; não é prova de existência de família ótima.

## 1. Vetores da testemunha

Usando a testemunha racional de `testemunha_racional_quase_otima_086602537.md`, os comprimentos e direções dos seis vetores (ângulos módulo 180°) são:

| Segmento | Comprimento aproximado | Direção módulo 180° |
|---|---:|---:|
| S1 | 7.7116547294 | 62.3956259077° |
| S2 | 4.4221332472 | 62.3956358316° |
| S3 | 6.1629522342 | 122.3956225997° |
| S4 | 6.1629522342 | 122.3956325236° |
| S5 | 6.1568092836 | 2.3956192917° |
| S6 | 12.4799216744 | 2.3956292156° |

As três classes de direção estão separadas por aproximadamente 60°. Dentro de cada par consecutivo, a diferença angular é da ordem de (10^{-5}) grau. Portanto, a testemunha tem a estrutura angular:
[
(	heta,	heta),quad
(	heta+60^circ,	heta+60^circ),quad
(	heta-60^circ,	heta-60^circ)
pmod {180^circ},
]
com pequenas perturbações diferentes em cada segmento.

## 2. Quase retorno do vértice P4 a P2

Na testemunha:
[
|P_4-P_2|=1.0674542862\times10^{-6}.
]
Equivalentemente,
[
|S_3+S_4|=1.0674542860\times10^{-6}.
]
Assim, S3 e S4 são quase vetores opostos de mesmo comprimento e P4 está extremamente próximo de P2. Isso é uma característica geométrica central da solução, não um erro de arredondamento: as coordenadas publicadas são decimais finitos e foram verificadas como racionais exatos.

S1 e S2 são quase paralelos com a mesma orientação. S5 e S6 são quase paralelos módulo 180°, com orientações opostas. No limite sugerido, a cadeia percorre uma direção, retorna quase ao vértice anterior por um par de segmentos e termina com dois segmentos quase colineares em sentidos opostos.

## 3. Modelo limite candidato

Escolha três direções unitárias (u,v,w), com ângulos projetivos separados por 60°:
[
u=(cos	heta,sin	heta),quad
v=(cos(	heta+pi/3),sin(	heta+pi/3)),quad
w=(cos(	heta-pi/3),sin(	heta-pi/3)).
]
A estrutura-limite observada sugere vetores da forma
[
S_1	o a u,quad S_2	o b u,quad
S_3	o c v,quad S_4	o-c v,quad
S_5	o d w,quad S_6	o-e w,
]
com (a,b,c,d,e>0). Nesse modelo, (P_4=P_2), e S1/S2, S3/S4 e S5/S6 ficam colineares por pares. O modelo-limite não é admissível; serve apenas como ponto de partida para perturbações.

Uma família válida teria de substituir as igualdades por perturbações que:
1. mantenham os dez cruzamentos não consecutivos próprios;
2. mantenham os dez pontos de cruzamento dois a dois distintos;
3. evitem concorrências triplas;
4. façam as seis direções convergirem às três classes acima;
5. preservem a positividade dos parâmetros de interseção para todo parâmetro finito.

## 4. O que já está provado e o que não está

**Provado:** a testemunha racional publicada é admissível, tem dez cruzamentos próprios distintos e funcional (a(P)=0.8660253749169021\ldots). A análise dos vetores acima é obtida diretamente de suas coordenadas exatas.

**Evidência numérica:** ao diminuir a margem imposta aos parâmetros de cruzamento de (10^{-4}) para (10^{-7}), os ótimos numéricos aproximam-se de (sqrt3/2). Isso sugere que alguns parâmetros de interseção se aproximam das extremidades.

**Conjectura de trabalho:** existe uma família perturbativa em torno do modelo de três direções equiespaçadas que mantém todos os cruzamentos próprios e cujo funcional tende a (sqrt3/2).

**Ainda não demonstrado:** a existência dessa família; as desigualdades determinantes simultâneas; a distinção dos dez pontos de cruzamento ao longo da família; e, portanto, (A_6=sqrt3/2).

## 5. Redução algébrica recomendada

O próximo passo não deve ser uma nova otimização irrestrita. Fixe a rotação (	heta=0) e use as três direções-base (0,pi/3,2pi/3), com seis desvios angulares pequenos:
[
	heta_i=	heta_{mathrm{base}(i)}+arepsilon_i.
]
Use cinco comprimentos positivos independentes no modelo limite (com a condição de retorno (S_3+S_4=0)); escolha um deles para normalização de escala. Expresse cada cruzamento por parâmetros afins (t_{ij},s_{ij}). Em seguida, resolva simbolicamente as condições de incidência e mantenha as desigualdades estritas como condições de sinal, sem as substituir por tolerâncias numéricas.

Uma parametrização racional de coordenadas é preferível: direções podem ser representadas por declives racionais próximos dos três declives-base, evitando funções trigonométricas na verificação final. Cada candidato deve ser validado por determinantes exatos, parâmetros afins racionais, distinção exata dos pontos e teste de não concorrência tripla.

## 6. Estado do caso M6

O intervalo certificado continua:
[
0.8660253749169021\ldots\le A_6\le\frac{\sqrt3}{2}.
]
A obstrução compacta anterior não exclui sequências quase ótimas com segmentos degenerando; esta testemunha reforça a necessidade de estudar o regime singular, em vez de exigir comprimentos uniformemente positivos.
