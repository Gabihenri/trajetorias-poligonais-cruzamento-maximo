# Caso M=8

## Estado matemático — 11/12/2026

Foi demonstrado o limite superior
\[
A_8\le\frac{\sqrt2}{2}.
\]
A prova usa os quatro segmentos ímpares e os quatro pares: cada classe forma um conjunto de quatro direções mutuamente separadas no círculo projetivo de circunferência angular \(\pi\).

Se a igualdade angular ocorrer, as direções ímpares e pares precisam ser equiespaçadas. As restrições cruzadas forçam o mesmo alinhamento:
\[
(\theta_1,\ldots,\theta_8)
\equiv(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi,
\]
a menos de rotação/reflexão e reordenação de origem angular.

Documento da prova: [limite_superior_rigidez_direcional.md](limite_superior_rigidez_direcional.md).

**Em aberto:** limite inferior, existência de família quase ótima, atingibilidade e possível contradição geométrica para o padrão rígido. Não declarar \(A_8=\sqrt2/2\) ainda.


## Não atingibilidade — 11/12/2026

Foi demonstrado que nenhuma trajetória admissível atinge (\sqrt2/2). Na igualdade angular, (S_1,S_2) são colineares consecutivos sem sobreposição, enquanto (S_4) teria de cruzar propriamente ambos; uma única transversal não pode intersectar a reta-suporte comum em dois pontos interiores distintos. Prova: `nao_atingibilidade_limite_sqrt2_2.md`.

Isso não determina o supremo: (A_8) ainda pode ser (\sqrt2/2) não atingido.


## Degeneração em sequências quase ótimas

Foi registrada uma fórmula exata para a distância, ao longo da reta de S4, entre suas interseções com as retas-suporte de S1 e S2. Sob limitação de \(\|P_3-P_1\|\) e afastamento angular uniforme dos denominadores, essa distância tende a zero quando as direções de S1 e S2 coalescem. A admissibilidade finita permite cruzamentos distintos arbitrariamente próximos; portanto, o lema identifica uma degeneração necessária, não uma contradição. Ver `coalescencia_cruzamentos_quase_otimos.md`.


## Cinco coalescências simultâneas

Para uma sequência quase ótima com normalização limitada e afastamento transversal uniforme, cada um dos segmentos \(S_4,\ldots,S_8\) cruza \(S_1\) e \(S_2\) em dois pontos cuja distância tende a zero. O resultado é condicional: não implica concorrência exata nem contradição com a admissibilidade finita. Documento: `cinco_coalescencias_simultaneas.md`.


## Arranjo-limite das cinco transversais

Sob hipóteses explícitas de compactação e não degenerescência, as retas-suporte de \(S_4,\ldots,S_8\) convergem para cinco transversais a uma reta comum \(L\), passando por pontos-limite \(Q_j\in L\). Se \(Q_j\ne Q_k\), a interseção das retas \(\ell_j,\ell_k\), quando existe, fica fora de \(L\); se \(Q_j=Q_k\), a concorrência tripla aparece somente no limite e não contradiz admissibilidade finita. Documento: `arranjo_limite_cinco_transversais.md`.
