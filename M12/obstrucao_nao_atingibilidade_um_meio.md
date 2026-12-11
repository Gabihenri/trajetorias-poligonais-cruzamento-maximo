# M12 — auditoria da tentativa de provar não atingibilidade

## Cota superior

Os seis segmentos ímpares são dois a dois não consecutivos. Suas direções, módulo \(\pi\), têm separação angular par a par pelo menos \(\pi/6\) se \(a(P)\geq 1/2\). Como os seis gaps cíclicos somam \(\pi\), todos seriam exatamente \(\pi/6\). Portanto, \(A_{12}\leq 1/2\).

## Restrição sobre a direção de S12

Sob a igualdade, após rotação, as direções ímpares são \(0^\circ,30^\circ,60^\circ,90^\circ,120^\circ,150^\circ\). Como \(S_{12}\) não é consecutivo a \(S_1,S_3,S_5,S_7,S_9\), sua direção teria de estar a pelo menos \(30^\circ\) dessas cinco direções. A interseção dos conjuntos permitidos reduz-se à direção \(150^\circ\), igual à direção de \(S_{11}\).

## Lacuna lógica

Isso demonstra apenas que \(S_{11}\) e \(S_{12}\) têm suportes colineares. Eles são consecutivos e compartilham um extremo, mas a definição de admissibilidade proíbe sobreposição colinear, não toda colinearidade consecutiva. Se os segmentos se estendem em sentidos opostos a partir do vértice comum, seus interiores podem ser disjuntos. A prova anterior não exclui essa possibilidade e, portanto, não prova a não atingibilidade.

## Estado correto

A cota superior \(A_{12}\leq 1/2\) e a família-limite documentada em `demonstracao_A12_supremo_um_meio_nao_atingido.md` sustentam \(A_{12}=1/2\), após validação conjunta de todas as margens para \(\varepsilon\) suficientemente pequeno. A questão de o supremo ser atingido permanece em aberto até que se prove uma obstrução adicional ou se encontre uma configuração admissível de igualdade.

Uma tentativa computacional anterior com direções \(0,15,\ldots,165\) graus não é testemunha de igualdade: sua separação mínima entre \(S_1\) e \(S_{12}\) é \(15^\circ\). Não deve ser citada como resultado.
