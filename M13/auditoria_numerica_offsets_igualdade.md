# M13 — auditoria corrigida e resultado construtivo

## Retificação da conclusão anterior

A conclusão anterior de inviabilidade numérica estava incorreta. O programa maximizava a margem comum δ e tratava `result.success == False` como ausência de solução. Em LP, `unbounded` não significa `infeasible`: o objetivo pode ser ilimitado numa região viável. Portanto, a frase anterior “nenhuma combinação foi considerada estritamente viável” deve ser descartada.

O script `M13/scripts/auditoria_offsets_lp.py` agora usa objetivo zero e resolve apenas a viabilidade. A análise dos padrões reduzidos e, sobretudo, a construção racional exata estão documentadas em `M13/teorema_A13_sin_pi_7.md`.

## Construção exata encontrada

Para θ_i=(i−1)π/14 e retas L_i: −sin(θ_i)x+cos(θ_i)y=c_i, use os offsets racionais listados no teorema A13. O verificador `M13/verificadores/verificar_A13_exato.py` confirma:

- 242 desigualdades estritas de incidência dos cruzamentos nos segmentos;
- 286 determinantes de triplas de retas não nulos, excluindo concorrência tripla;
- offsets todos racionais.

Os endpoints livres dos dois segmentos extremos podem ser escolhidos além do cruzamento mais distante em cada reta extrema. A configuração é admissível e atinge o valor sin(π/7).

## Resultado atualizado

A cota superior geral fornece A_13≤sin(π/7). A construção admissível com direções θ_i=(i−1)π/14 tem separação angular projetiva mínima π/7 e, portanto, atinge a cota. Conclui-se

A_13=sin(π/7), com máximo atingido.

## Reprodutibilidade

O verificador usa aritmética algébrica exata do SymPy para testar positividade estrita das 242 expressões e não nulidade dos 286 determinantes. A conclusão não depende da classificação numérica do LP. A antiga conclusão de inviabilidade foi causada por erro na interpretação do status `unbounded`.