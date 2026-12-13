# M8 — Caso B: rigidez dos pares consecutivos com direções-limite iguais

## Contexto

No Caso B, a classificação anterior mostrou que, após uma subsequência comum, existem pontos
[
Q_j=P_1^*-r_jd\in L,\qquad j=4,\ldots,8,
]
onde L é a reta suporte comum de S1* e S2*. Cada Qj pertence ao segmento-limite Sj* (incluindo a possibilidade de Sj* ser degenerado).

O padrão angular rígido é:
[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi.
]

## Lema de unicidade da interseção

Se Sj* e S(j+1)* são ambos não degenerados e têm a mesma direção projetiva, então, por compartilharem o vértice Pj*, seus suportes são a mesma reta. Se essa reta não é paralela a L, sua interseção com L é um único ponto. Como Qj pertence a Sj* e Q(j+1) pertence a S(j+1)*:
[
Q_j=Q_{j+1}.
]

A reta de direção π/4 ou 3π/4 não é paralela a L, cuja direção é 0 módulo π.

## Aplicações

Se S4* e S5* são não degenerados:
[
\boxed{Q_4=Q_5,\quad r_4=r_5.}
]
Se S7* e S8* são não degenerados:
[
\boxed{Q_7=Q_8,\quad r_7=r_8.}
]

Assim, se os quatro segmentos S4*,S5*,S7*,S8* forem não degenerados, os cinco parâmetros radiais reduzem-se a no máximo três valores independentes:
[
r_4=r_5,\qquad r_6,\qquad r_7=r_8.
]

## Incidências adicionais que se colapsam

Sob a hipótese de S4* e S5* não degenerados, seus suportes coincidem e contêm P4* e P5*, pois P4* é o vértice comum e P5* pertence ao suporte de S5*. Como Q4=Q5 pertence a essa reta, o limite da interseção obrigatória entre S4 e S6, se os dois segmentos-limite forem não degenerados, deve estar na interseção do suporte comum de S4*,S5* com o suporte de S6*. O ponto P5* já pertence a ambos: S6* começa em P5*, e P5* está na reta comum. Portanto essa interseção-limite é P5* quando as direções são distintas.

Isso não contradiz o cruzamento próprio nas trajetórias finitas: o ponto de cruzamento pode tender ao extremo P5*.

Analogamente, a coincidência dos suportes de S7* e S8* pode fazer cruzamentos-limite com S6* colapsarem em P7*.

## Limitações

1. Se um dos segmentos do par degenera, a igualdade Qj=Q(j+1) não decorre do argumento de suportes coincidentes.
2. Mesmo quando os suportes coincidem, os segmentos-limite podem sobrepor-se; isso é permitido como degeneração do limite, embora a sobreposição não seja permitida nas trajetórias finitas.
3. A localização dos cruzamentos-limite nos vértices compartilhados não implica contradição, pois cruzamentos próprios finitos podem convergir a extremidades.

## Classificação

Lema condicional rigoroso e redução de parâmetros nos subcasos não degenerados. Não exclui o Caso B. A análise deve agora separar as quatro possibilidades de degeneração em S4*,S5*,S7*,S8* e usar os cruzamentos obrigatórios com S6* e entre os pares não consecutivos.
