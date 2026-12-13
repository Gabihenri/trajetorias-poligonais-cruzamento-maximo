# Teorema — valor exato de A_22

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias poligonais admissíveis com 22 segmentos, sob as condições de cruzamento próprio de todos os pares não consecutivos, ausência de concorrências triplas e distinção dos pontos de cruzamento,
[
oxed{A_{22}=sinleft(rac{pi}{11}ight).}
]
O supremo não é atingido por nenhuma trajetória admissível.

## 1. Cota superior

Entre os 22 segmentos, os 11 segmentos de índices ímpares são dois a dois não consecutivos. Suas direções são 11 pontos distintos do círculo projetivo de comprimento angular (pi).

Se a menor distância angular projetiva entre quaisquer dois segmentos não consecutivos é (a_	heta), então as 11 direções ímpares têm separação mútua pelo menos (a_	heta). Ordenando-as ciclicamente, a soma dos 11 intervalos angulares é (pi), de modo que
[
a_	hetaleqrac{pi}{11}.
]
Como (a(P)) é o seno da menor distância angular projetiva (distâncias em ([0,pi/2])),
[
A_{22}leqsinleft(rac{pi}{11}ight).
]

## 2. Família perturbativa

Para (k=0,ldots,10), defina
[
	heta_{2k+1}(arepsilon)=rac{kpi}{11},qquad
	heta_{2k+2}(arepsilon)=rac{kpi}{11}+arepsilon.
]
Considere os suportes
[
L_i(arepsilon):quad
-sin(	heta_i(arepsilon))x+
cos(	heta_i(arepsilon))y=c_i(arepsilon),
]
com offsets
[
egin{aligned}
(c_1,ldots,c_{22})=(&0,-3.02211794,3.02574093,-3.02750209,\
&2.98018641,-2.99450779,3.02686243,-2.99512008,\
&2.98166111,-3.00762757,3.02090101,-3.02181043,\
&2.97557519,-2.98811897,3.00209553,-3.02918995,\
&2.99815596,-3.01938449,3.01127490,-2.99991192,\
&2.97643388,6arepsilon).
end{aligned}
]
Os 21 primeiros offsets são racionais exatos (decimais finitos); o último depende de (arepsilon).

Seja
[
X_i(t)=c_i(arepsilon)(-sin	heta_i,cos	heta_i)
+t(cos	heta_i,sin	heta_i).
]
Defina os vértices internos por
[
P_i=L_i(arepsilon)cap L_{i+1}(arepsilon),
quad i=1,ldots,21,
]
e os extremos por
[
P_0=X_1(-11),qquad P_{22}=X_{22}(-11).
]
A trajetória é (P_0,P_1,ldots,P_{22}).

## 3. Admissibilidade para todo epsilon suficientemente pequeno

A prova usa uma configuração-limite em (arepsilon=0), certificada com aritmética racional intervalar.

### 3.1 Ausência de concorrências triplas

No limite, os ângulos dos dois suportes de cada par coincidem, mas seus offsets são distintos. Para cada uma das
[
inom{22}{3}=1540
]
triplas de suportes, o determinante de incidência é estritamente diferente de zero.

O verificador intervalar prova que todos os intervalos determinantes excluem zero, com limite inferior para o valor absoluto mínimo
[
0.00292169326083632>0.
]
Como cada determinante depende continuamente de (arepsilon), e há somente 1540 triplas, existe um (arepsilon_1>0) tal que nenhum trio de suportes é concorrente para (0<arepsilon<arepsilon_1).

### 3.2 Ordem dos cruzamentos nos segmentos internos

Para cada suporte interno (L_i), um dos dois suportes adjacentes pertence ao mesmo par quase paralelo. O outro suporte adjacente tem direção-base vizinha e determina um vértice finito no limite (arepsilon=0).

No limite, os 380 cruzamentos com suportes não consecutivos ficam estritamente depois desse vértice finito, na coordenada orientada (t). O certificado intervalar fornece margem mínima
[
10.5236759506091>0.
]
Essas 380 desigualdades envolvem apenas interseções entre direções-base distintas; seus parâmetros são contínuos em (arepsilon) na vizinhança de zero. Logo permanecem estritas para todo (arepsilon) suficientemente pequeno.

Resta verificar o outro extremo do segmento. Para cada par quase paralelo, escreva
[
A_k=L_{2k+1},qquad B_k=L_{2k+2}.
]
Os offsets no limite satisfazem
[
c_{2k+2}(0)-c_{2k+1}(0)<0
quad(k=0,ldots,10).
]
Como a diferença angular orientada de (A_k) para (B_k) é (arepsilon), o parâmetro do cruzamento (A_kcap B_k), medido em qualquer uma das duas retas, tende a (+infty) quando (arepsilon	o0^+). Portanto, para (arepsilon>0) suficientemente pequeno, o vértice do lado quase paralelo fica além de todos os cruzamentos não consecutivos, que permanecem finitos. Assim, todos os cruzamentos não consecutivos pertencem ao interior de cada segmento interno.

### 3.3 Segmentos extremos

Os 40 cruzamentos não consecutivos nos dois suportes extremos ficam estritamente depois do parâmetro inicial (t=-11) no limite, com margem intervalar mínima
[
0.260236857527945>0.
]
Por continuidade, essas desigualdades permanecem estritas para (arepsilon) suficientemente pequeno. O outro extremo de cada segmento terminal é o cruzamento do par quase paralelo correspondente, cujo parâmetro tende a (+infty). Portanto todos os cruzamentos requeridos ficam no interior dos segmentos extremos.

### 3.4 Distinção das direções e dos pontos de cruzamento

Para (0<arepsilon<pi/22), os 22 suportes têm direções distintas módulo (pi): os pares quase paralelos diferem por (arepsilon), e direções de pares-base distintos permanecem separadas. Logo cada par de suportes tem uma única interseção.

A ausência de concorrências triplas, já garantida na seção 3.1 para (arepsilon) suficientemente pequeno, implica que interseções de pares distintos não coincidem. Como as direções dos suportes são distintas, não há suportes coincidentes nem sobreposição colinear.

Reunindo as seções 3.1–3.4, existe (arepsilon_0>0) tal que a trajetória definida acima é admissível para todo
[
0<arepsilon<arepsilon_0.
]
Não é necessário determinar numericamente (arepsilon_0): a prova de existência decorre de um número finito de desigualdades estritas certificadas no limite e de continuidade, junto com a divergência positiva dos 11 parâmetros dos pares quase paralelos.

## 4. Valor funcional da família

As direções dos suportes (A_k) formam uma malha regular de passo (pi/11), assim como as direções (B_k), deslocadas por (arepsilon).

Os pares (A_k,B_k) correspondem a segmentos consecutivos e não entram na minimização. Entre os pares não consecutivos, a menor distância angular projetiva é
[
rac{pi}{11}-arepsilon,
]
atingida, por exemplo, entre (B_k) e (A_{k+1}), e também na vizinhança projetiva dos extremos da malha. Para (0<arepsilon<pi/22), essa distância está em ((0,pi/2)), onde o seno é crescente. Portanto
[
a(P_arepsilon)=
sinleft(rac{pi}{11}-arepsilonight).
]
Consequentemente,
[
lim_{arepsilon	o0^+}a(P_arepsilon)
=sinleft(rac{pi}{11}ight).
]
Logo
[
A_{22}geqsinleft(rac{pi}{11}ight).
]
Com a cota superior da seção 1,
[
oxed{A_{22}=sinleft(rac{pi}{11}ight).}
]

## 5. Não atingibilidade

A cota superior não pode ser atingida por trajetória admissível. A prova combinatória está registrada em `estado_parcial_M22.md`: a igualdade forçaria os conjuntos de direções dos segmentos ímpares e pares a coincidirem; o emparelhamento adjacente único forçaria (S_1,S_2) a serem colineares na mesma reta-suporte, o que contradiz a exigência de cruzamentos próprios e distintos com (S_4).

Portanto o supremo é exato, mas não é máximo.

## 6. Certificado computacional reproduzível

Arquivo:
`M22/verificadores/verificar_M22_limite_parametrico.py`

Execução GitHub Actions (Python 3.13):
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064347525

Saída certificada:
- 1540/1540 determinantes de triplas excluem zero;
- 380/380 desigualdades finitas de ordem interior são estritas;
- 40/40 desigualdades de extremos são estritas;
- diferenças de offsets dos 11 pares têm o sinal exigido.

As margens intervalares positivas são as indicadas nas seções 3.1–3.3. O código usa apenas a biblioteca padrão Python e aritmética racional intervalar.

## Conclusão

[
oxed{A_{22}=sin(pi/11),quad	ext{supremo não atingido}.}
]
