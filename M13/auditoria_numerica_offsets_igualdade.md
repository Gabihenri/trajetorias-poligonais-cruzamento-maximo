# M13 — auditoria numérica do sistema de offsets na configuração angular de igualdade

## Objetivo

Fixar as direções
\[
\theta_i=(i-1)\pi/14,\quad i=1,\ldots,13,
\]
e testar se existem offsets \(c_i\) para as retas
\[
L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i
\]
tais que todos os cruzamentos exigidos ocorram no interior dos segmentos delimitados pelas interseções com as retas consecutivas.

## Coordenada de cruzamento

Na reta \(L_i\), use o vetor tangente unitário \(d_i=(\cos\theta_i,\sin\theta_i)\). A coordenada tangencial da interseção com \(L_j\) é
\[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}
{\sin(\theta_j-\theta_i)}.
\]
Esta expressão é linear nos offsets para as direções fixadas.

## Condições de interioridade

Para cada segmento interno \(S_i\), todas as coordenadas \(t_{ij}\), com \(j\notin\{i-1,i,i+1\}\), precisam ficar estritamente entre \(t_{i,i-1}\) e \(t_{i,i+1}\). Escolhida uma orientação \(\sigma_i\in\{-1,+1\}\), as condições são
\[
\sigma_i(t_{ij}-t_{i,i-1})>0,
\qquad
\sigma_i(t_{i,i+1}-t_{ij})>0.
\]

Os dois segmentos extremos também impõem condições: para \(S_1\), todos os cruzamentos com \(L_3,\ldots,L_{13}\) precisam estar do mesmo lado de \(P_1=L_1\cap L_2\); para \(S_{13}\), todos os cruzamentos com \(L_1,\ldots,L_{11}\) precisam estar do mesmo lado de \(P_{12}=L_{12}\cap L_{13}\). Essas condições permitem que os endpoints livres sejam prolongados para além do último cruzamento em cada extremo.

## Correção da enumeração

A primeira versão do script enumerava apenas as orientações dos onze segmentos internos (\(2^{11}\)) e omitia as condições dos dois segmentos extremos. Portanto, aquela contagem não constituía uma auditoria completa.

O script foi corrigido em M13/scripts/auditoria_offsets_lp.py. A versão corrigida enumera todas as
\[
2^{13}=8192
\]
combinações de orientação, incluindo os dois segmentos extremos, e exige uma margem comum positiva. Na execução independente com SciPy/HiGHS, nenhuma combinação foi considerada estritamente viável.

## Classificação e limitações

**Resultado: evidência numérica completa para o modelo linear de offsets com as direções fixadas, não prova exata.** O cálculo usa coeficientes trigonométricos em ponto flutuante. Não foi produzido certificado exato de Farkas no campo algébrico correspondente.

A conclusão permitida é somente: o LP numérico não encontrou offsets que realizem a configuração angular uniforme exata. Não se pode afirmar impossibilidade matemática sem certificado exato.

Além disso, mesmo que a configuração exata não seja realizável, isso não exclui uma sequência de trajetórias admissíveis com direções e offsets variáveis que se aproxime da configuração angular de igualdade. Logo, não determina se \(A_{13}\) é igual à cota superior como supremo.

## Próximas tarefas

1. Gerar certificado de inviabilidade exato no campo real algébrico gerado pelos valores trigonométricos de múltiplos de \(\pi/14\).
2. Investigar famílias admissíveis com direções que tendam à configuração uniforme, sem exigir offsets convergentes.
3. Determinar o valor de \(A_{13}\), distinguindo máximo atingido, supremo não atingido e cota não ótima.
