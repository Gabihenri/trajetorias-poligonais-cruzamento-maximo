# M8 — parâmetros exatos das interseções entre segmentos finais

## 1. Trechos transversais e segmentos completos

Para j=4,...,8, sejam Xj e Yj os cruzamentos de Sj com S1 e S2. Defina:
dj=Yj-Xj,
Lj(t)=Xj+t dj.

Como Xj e Yj são pontos interiores de Sj, existe um intervalo (ell_j,r_j), com ell_j<0 e r_j>1, tal que o segmento completo Sj corresponde a ell_j<t<r_j. O trecho transversal XjYj corresponde apenas a 0<t<1.

## 2. Interseção de dois suportes

Para j≠k e [dj,dk]≠0, os suportes de Lj e Lk encontram-se em parâmetros tj,tk dados por:
tj=[Xk-Xj,dk]/[dj,dk],
tk=[Xk-Xj,dj]/[dj,dk],
onde [a,b]=a_x b_y-a_y b_x.

Derivação: resolver
Xj+tj dj=Xk+tk dk
e tomar produtos vetoriais sucessivos com dk e dj.

## 3. Critérios distintos

Os trechos transversais XjYj e XkYk cruzam propriamente se:
0<tj<1 e 0<tk<1.

Os segmentos completos Sj e Sk cruzam propriamente se:
ell_j<tj<r_j e ell_k<tk<r_k,
além da transversalidade e da condição de interior.

Assim, o cruzamento obrigatório dos segmentos completos não implica que os trechos XjYj se cruzem. O ponto pode estar fora do trecho transversal, mas ainda dentro dos segmentos completos.

## 4. Relevância para M8

As fórmulas fornecem um teste algébrico exato para os pares não consecutivos entre S4,...,S8. A próxima tarefa é expressar ell_j,r_j em termos dos vértices compartilhados e combinar as desigualdades de interior com a cadeia P3,P4,P5,P6,P7,P8.

Não se deve assumir ell_j=0 ou r_j=1: Xj e Yj são interiores, não necessariamente extremos, de Sj.

## 5. Status

Resultado algébrico estabelecido. Ainda não foi obtida contradição global nem uma construção admissível completa de oito segmentos.
