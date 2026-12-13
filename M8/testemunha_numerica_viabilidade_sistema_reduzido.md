# M8 — testemunha numérica de viabilidade do sistema reduzido

## Resultado

Uma busca numérica encontrou parâmetros positivos (q_j,r_j), para (j=3,ldots,9), que satisfazem simultaneamente:
- sinais alternados (H_3<0,H_4>0,H_5<0,H_6>0,H_7<0,H_8>0);
- (q_j) estritamente no intervalo vertical (I_j) para (j=4,ldots,8);
- as 24 desigualdades de incidência (H_{jk}\in I_j\cap I_k) para os seis pares finais ((4,6),(4,7),(4,8),(5,7),(5,8),(6,8));
- positividade de (q_j,r_j) e denominadores usados não nulos.

Valores aproximados encontrados:

| j | q_j | r_j | H_j |
|---:|---:|---:|---:|
| 3 | 7.678747 | 4.529397 | -8.591936 |
| 4 | 1.441875 | 7.344804 | 1.718363 |
| 5 | 0.210174 | 1.346482 | -1493.682758 |
| 6 | 4.697071 | 1.342450 | 5.476057 |
| 7 | 0.662535 | 0.217253 | -0.185641 |
| 8 | 0.988651 | 0.156919 | 5.834497 |

Alturas de cruzamento:
| Par | H_jk |
|---|---:|
| (4,6) | 0.713838 |
| (4,7) | 1.465630 |
| (4,8) | 1.451770 |
| (5,7) | 0.123144 |
| (5,8) | 0.107483 |
| (6,8) | 5.187923 |

A verificação numérica confirma que cada (H_{jk}) está estritamente dentro dos dois intervalos correspondentes e que cada (q_j) é interior ao seu intervalo.

## Conclusão lógica

A testemunha refuta a hipótese de que as 24 desigualdades reduzidas, junto com os sinais alternados e a interioridade dos pontos (q_j), sejam por si só incompatíveis.

**Ela não é uma trajetória admissível M8.** Não foram impostos/verificados aqui todos os cruzamentos entre os segmentos iniciais e finais, as coordenadas e incidências completas dos vértices, nem a separação de todos os pontos de cruzamento e a ausência de concorrências múltiplas. Além disso, a magnitude muito grande de (H_5) indica uma configuração numericamente mal condicionada.

## Próximo passo

Adicionar as condições de cruzamento entre (S_1,S_2,S_3) e (S_4,ldots,S_8), além das relações de vértices compartilhados e dos parâmetros dos extremos. A busca deve ser tratada como triagem computacional, seguida de verificação exata/racional da testemunha caso se encontre uma candidata completa.
