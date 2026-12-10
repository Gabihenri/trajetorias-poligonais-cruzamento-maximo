# M=7 — simetria de reversão e redução das ordens globais

Data: 2026-12-10

## 1. Ação geométrica

Considere a trajetória dualizada pelas retas
\[
L_i:\ y=t_i x-z_i,\qquad i=1,\ldots,7.
\]
A admissibilidade depende de cruzamentos próprios e da posição dos cruzamentos nos segmentos finitos.

Duas operações preservam essas propriedades:

1. **Reversão da trajetória:** substituir a sequência de vértices
   \(P_0,P_1,\ldots,P_7\) por \(P_7,P_6,\ldots,P_0\). No rótulo dos segmentos/retas, isso corresponde a \(i\mapsto 8-i\).
2. **Reflexão horizontal:** aplicar \((x,y)\mapsto(-x,y)\) no plano primal. Na representação dual, isso troca \(t_i\mapsto-t_i\), sem alterar \(z_i\). A reflexão preserva incidência, cruzamento próprio e interioridade em segmentos.

A composição pode ser usada para retornar à convenção de normalização \(t_1<t_3\).

## 2. Ação sobre uma ordem

Escreva uma ordem normalizada como a lista
\[
\pi=(\pi_1,\ldots,\pi_7),
\]
onde \(t_{\pi_1}<\cdots<t_{\pi_7}\), e a condição canônica é
\(\operatorname{pos}_\pi(1)<\operatorname{pos}_\pi(3)\).

Defina primeiro
\[
q=(8-\pi_1,\ldots,8-\pi_7).
\]
Se \(\operatorname{pos}_q(1)<\operatorname{pos}_q(3)\), ponha
\(T(\pi)=q\). Caso contrário, ponha
\[
T(\pi)=q^{\mathrm{rev}}.
\]
O segundo caso corresponde à reflexão horizontal para restaurar a convenção \(t_1<t_3\).

Como a reversão da trajetória e a reflexão horizontal são involuções geométricas que comutam, a transformação normalizada satisfaz
\[
T(T(\pi))=\pi.
\]
Logo, as ordens se decompõem em órbitas de tamanho 1 ou 2.

## 3. Contagem das ordens fixas

Há \(7!/2=2520\) ordens normalizadas.

Uma ordem fixa não pode ocorrer no ramo \(T(\pi)=q\), pois isso exigiria
\(\pi_j=8-\pi_j\) em todas as posições, impossível para rótulos inteiros de 1 a 7.

No ramo em que se reverte a lista, a condição de ponto fixo é
\[
\pi_j=8-\pi_{8-j},\qquad j=1,\ldots,7.
\]
Em particular, o elemento central é 4, e os três pares simétricos são
\[
(1,7),\quad(2,6),\quad(3,5).
\]
Os três pares podem ocupar as três posições simétricas em \(3!\) maneiras, e a orientação dentro de cada par pode ser escolhida em \(2^3\) maneiras. Há, portanto, \(3!\,2^3=48\) listas fixas antes da condição canônica. Exatamente metade satisfaz
\(\operatorname{pos}_\pi(1)<\operatorname{pos}_\pi(3)\), pois trocar simultaneamente os rótulos de cada par complementar permuta as duas possibilidades. Assim, há
\[
48/2=24
\]
ordens fixas na coleção normalizada.

## 4. Número de órbitas

Pelo lema de Burnside para a ação do grupo de duas operações,
\[
N_{\mathrm{órbitas}}=\frac{2520+24}{2}=1272.
\]
Equivalentemente, existem 24 órbitas unitárias e
\((2520-24)/2=1248\) órbitas duplas.

## 5. Consequência lógica

A redução de 2.520 para 1.272 é uma redução **por simetria geométrica provada**. Duas ordens na mesma órbita têm o mesmo status de realizabilidade e podem ser representadas por uma única análise.

Isso não demonstra que qualquer uma das 1.272 classes seja realizável. Também não permite transferir automaticamente certificados entre ordens que não estejam na mesma órbita.

A classificação 30/2 das 32 orientações para a ordem crescente continua sendo um resultado local dessa ordem. A próxima etapa é aplicar a ação \(T\) à lista de ordens e escolher representantes canônicos das 1.272 órbitas antes de qualquer nova análise de viabilidade.

## 6. Verificação combinatória reproduzível

O cálculo de contagem pode ser reproduzido sem geometria numérica:

```python
from itertools import permutations

orders = [
    p for p in permutations(range(1, 8))
    if p.index(1) < p.index(3)
]

def symmetry(p):
    q = tuple(8 - i for i in p)
    if q.index(1) < q.index(3):
        return q
    return q[::-1]

assert len(orders) == 2520
assert all(symmetry(symmetry(p)) == p for p in orders)

fixed = [p for p in orders if symmetry(p) == p]
orbits = {min(p, symmetry(p)) for p in orders}

assert len(fixed) == 24
assert len(orbits) == 1272
```

A verificação enumerativa confirma a contagem; a justificativa de que a transformação preserva admissibilidade é a equivalência geométrica da seção 1.
