# M8 — Exclusão completa do Caso A2

## Teorema

No Caso A, suponha:
- S1* e S2* não degenerados, com mesma orientação;
- padrão angular-limite (0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4);
- S5*={P4*};
- S4* não degenerado.

Então ocorre contradição. Portanto, o Caso A2 é impossível.

## Passo 1 — incidências decorrentes da degeneração de S5*

Como S5 converge ao ponto P4* e cruza S7 e S8 propriamente em cada trajetória, o lema de incidência degenerada dá:
[
P_4^*\in S_7^*,\qquad P_4^*\in S_8^*.
]

Como S4* é não degenerado e cruza S1 e S2, pelo lema de incidência do Caso A:
[
P_1^*\in S_4^*.
]

## Passo 2 — mostrar que P4* pertence à reta diagonal por P1*

Há dois casos.

### Caso A2a: algum entre S7* e S8* é não degenerado

Esse segmento final, pelo lema de incidência, contém P1*. Seu suporte tem direção 3pi/4. O ponto P4* pertence a esse segmento e também a S4*. O suporte de S4* tem direção pi/4. Como essas retas têm direções distintas e ambas passam por P1* (a reta de S4* passa por P1* pelo Passo 1), sua interseção única é P1*. Portanto:
[
P_4^*=P_1^*.
]

### Caso A2b: S7* e S8* são ambos degenerados

Escreva S7*={P6*} e S8*={P7*}. Como P4* pertence a ambos:
[
P_4^*=P_6^*=P_7^*.
]
Como S5*={P4*}, P5*=P4*. Assim P4* pertence a S4* e, pelo Passo 1, P1* também pertence a S4*. Logo P4* está na reta de direção pi/4 por P1*.

Em ambos os casos, P4* pertence à reta D de direção pi/4 por P1*.

## Passo 3 — propagar a reta por S3*

S3* e S4* têm a mesma direção-limite pi/4 e compartilham P3*. Como P4* pertence à reta D, e P3*,P4* são extremidades de S4*, o ponto P3* pertence a D.

Se S3* é não degenerado, seu suporte é paralelo ao de S4* e passa por P3*; portanto coincide com D. Logo P2*∈D.

Se S3* é degenerado, P2*=P3*∈D.

Assim, em todos os casos:
[
P_2^*\in D.
]

## Passo 4 — contradição com S1* e S2*

Como S1* e S2* têm a mesma orientação e são não degenerados, P2* pertence à reta horizontal L de direção 0 por P1*. A reta D tem direção pi/4 e também passa por P1*. Como L e D são distintas:
[
P_2^*=P_1^*.
]
Isso contradiz a não degeneração de S2*.

Conclui-se que o Caso A2 é impossível.

## Alcance

A prova não exclui o subcaso A3 em que S4* e S5* degeneram simultaneamente. Também não exclui o Caso B nem casos em que S1* ou S2* degeneram. A conclusão é restrita às hipóteses enunciadas.
