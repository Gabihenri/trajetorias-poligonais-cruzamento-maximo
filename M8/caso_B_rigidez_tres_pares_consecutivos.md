# M8 — Caso B: rigidez dos três pares consecutivos

## Hipóteses

No Caso B, S1* e S2* são não degenerados e têm suportes coincidentes na reta L. A rigidez angular do empacotamento é:
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
]

Para j≥4, os cruzamentos próprios Sj∩S1 e Sj∩S2 determinam, após subsequência, um ponto Qj∈L∩Sj*. Para S3, embora não haja cruzamento com S2 (são consecutivos), existe o cruzamento próprio S3∩S1, pois os índices diferem por 2. Extraindo subsequência, seu ponto-limite Q3 pertence a L∩S3*.

## Lema de rigidez

Se dois segmentos-limite consecutivos AB e BC têm a mesma direção projetiva não paralela a L, e cada um contém um ponto-limite de incidência com L, então esses pontos coincidem. Isso permanece válido se um ou ambos os segmentos degenerarem:
[
Q_{AB}=Q_{BC}.
]
Se ambos são não degenerados, os suportes coincidem e intersectam L uma única vez. Se um degenera, seu ponto é B, que pertence ao outro segmento e a L; a direção do outro segmento determina interseção única. Se ambos degeneram, ambos são B.

## Aplicação aos três pares

### Par (S3*,S4*)

As direções-limite são ambas π/4. Q3 pertence a S3*∩L e Q4 pertence a S4*∩L. Logo:
[
\boxed{Q_3=Q_4=:Q_{34}.}
]

### Par (S5*,S6*)

As direções-limite são ambas π/2. Logo:
[
\boxed{Q_5=Q_6=:Q_{56}.}
]

### Par (S7*,S8*)

As direções-limite são ambas 3π/4. Logo:
[
\boxed{Q_7=Q_8=:Q_{78}.}
]

Assim, as incidências com L de todos os segmentos S3,...,S8 reduzem-se a três pontos:
[
Q_{34},\quad Q_{56},\quad Q_{78}.
]

## Consequências de sobreposição

Para cada par consecutivo acima, se Qij for diferente do vértice compartilhado, os dois segmentos-limite são não degenerados e se sobrepõem em um trecho positivo, com reversão do sentido orientado no vértice. Se Qij coincidir com o vértice compartilhado, essa sobreposição positiva não é forçada.

## Cruzamento adicional S4×S6

Em cada trajetória finita, S4 e S6 cruzam propriamente. Seus pontos de cruzamento têm subsequência convergente Z∈S4*∩S6*. Como S4* tem direção π/4 e S6* tem direção π/2 quando não degenerados, a incidência-limite pode impor uma localização adicional; se algum degenera, a análise precisa ser feita com o ponto-limite do segmento. Não se presume que o cruzamento permaneça interior no limite.

## Classificação

A igualdade dos pontos-limite nos três pares é rigorosa e inclui degenerações. A redução a três pontos não exclui o Caso B. O cruzamento S4×S6 é a próxima incidência a explorar, juntamente com S3×S5, S4×S7, S5×S7 e S6×S8.
