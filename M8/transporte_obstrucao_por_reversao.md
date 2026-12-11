# M=8 — transporte da obstrução por reversão da trajetória

## Proposição

A obstrução de quatro cruzamentos provada para o ramo com
\[
S_5^*=S_6^* = \{O\}
\]
e \(S_1^*,S_2^*,S_3^*,S_4^*\) não degenerados tem uma versão equivalente, por reversão da ordem dos vértices, para o ramo com
\[
S_3^*=S_4^* = \{O\}
\]
e \(S_5^*,S_6^*,S_7^*,S_8^*\) não degenerados, desde que a configuração-limite e a parametrização de primeira ordem sejam as imagens exatas uma da outra pela reversão.

## Prova por invariância

Dada uma trajetória
\[
P_0,P_1,\ldots,P_8,
\]
defina a trajetória reversa
\[
Q_i=P_{8-i},\qquad i=0,\ldots,8.
\]
Seu segmento \(T_i=Q_{i-1}Q_i\) é o segmento original \(S_{9-i}\) percorrido no sentido contrário. Logo:
- segmentos não degenerados permanecem não degenerados;
- cruzamentos próprios permanecem próprios;
- pontos de cruzamento distintos permanecem distintos;
- ausência de concorrência tripla permanece;
- o funcional angular \(a(P)\) é preservado, pois as direções são apenas reindexadas e invertidas modulo \(\pi\).

A transformação de índices é
\[
i\longmapsto 9-i.
\]
Assim, o par colapsado \((S_5,S_6)\) transforma-se no par \((T_4,T_3)\), isto é, \((T_3,T_4)\). Os segmentos não degenerados \(S_1,S_2,S_3,S_4\) transformam-se em \(T_8,T_7,T_6,T_5\).

Portanto, se existisse uma sequência admissível no ramo reverso com \(T_3^*=T_4^*=\{O\}\) e os outros quatro segmentos correspondentes não degenerados, sua reversão produziria uma sequência no ramo já eliminado. Contradição.

\[
\boxed{\text{O ramo reverso correspondente também está eliminado.}}
\]

## Limite lógico

A conclusão é apenas para a imagem exata, por reversão, das hipóteses do teorema anterior. Não elimina:
- colapsos simples em apenas um segmento;
- colapsos em outros pares rígidos;
- padrões com vários pares colapsados;
- esqueletos em que os segmentos não degenerados restantes não correspondem à configuração-limite anterior;
- sequências sem a expansão regular/subsequência parametrizada exigida no teorema-base.

A simetria de reversão não autoriza transportar a prova para um padrão apenas visualmente semelhante. É necessário verificar a correspondência integral das hipóteses.
