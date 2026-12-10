# Auditoria de proveniência e estado do resultado M=5

Data: 10/12/2026  
Objetivo: impedir que uma afirmação sobre A_5 seja publicada sem a construção geométrica e a prova que a sustentam.

## 1. Afirmação atualmente registrada

O README de M5 e o Documento Mestre registram
\[
A_5=\frac{\sqrt3}{2},
\]
com máximo atingido.

O Documento Mestre também informa que uma construção anterior teria usado vetores consecutivos com direções iniciando por 0°, 195° e 60°, mas declara que as coordenadas completas ainda precisam ser recuperadas do registro original. Essa informação parcial não determina uma trajetória única e não permite reconstruir com segurança os vértices.

## 2. Conflito nos registros históricos recuperados

A recuperação de contexto encontrou registros divergentes:

- Em 08/12/2026, os registros disponíveis indicavam apenas o limite inferior \(\sin(2\pi/7)\le A_5\le\sqrt3/2\), com realização geométrica pendente.
- Também em 08/12/2026, duas configurações angulares específicas foram descartadas, e uma família interior de parâmetros permaneceu sem resolução.
- Em 10/12/2026, apareceram resumos afirmando que \(A_5=\sqrt3/2\) estaria provado e atingido, mas esses resumos não continham coordenadas, vetores completos, parâmetros nem verificações geométricas.

Esses registros não são suficientes para identificar qual cálculo ou construção resolveu a pendência entre 08/12 e 10/12. A afirmação posterior pode corresponder a um avanço real, mas não há demonstração ou testemunha recuperada nos materiais consultados que permita auditá-lo.

## 3. O que não deve ser feito

- Não completar os vetores por inferência a partir dos três ângulos parciais.
- Não inventar coordenadas racionais ou aproximadas.
- Não tratar uma lista de direções como prova de que os segmentos finitos cruzam propriamente.
- Não apagar o resultado histórico nem substituir silenciosamente seu estado.
- Não declarar a construção atingente reproduzível até recuperar seus dados e validar os seis pares não consecutivos.

## 4. Dados necessários para fechar o registro

- [ ] Recuperar os cinco vetores consecutivos completos ou os seis vértices P_0,...,P_5.
- [ ] Registrar se os dados são exatos, racionais, algébricos ou numéricos aproximados.
- [ ] Calcular todos os seis pares não consecutivos: (1,3), (1,4), (1,5), (2,4), (2,5), (3,5).
- [ ] Para cada par, registrar os parâmetros de interseção nos dois segmentos e provar que ambos pertencem estritamente a (0,1).
- [ ] Verificar que os seis pontos de cruzamento são distintos.
- [ ] Verificar ausência de concorrência tripla e de sobreposição colinear.
- [ ] Calcular exatamente os dez senos angulares correspondentes aos pares não consecutivos.
- [ ] Demonstrar que o mínimo é exatamente \(\sqrt3/2\).
- [ ] Registrar um verificador independente, dados de entrada, dependências, comando e saída.
- [ ] Relacionar a construção à prova do limite superior geral, sem usar o próprio resultado como premissa.

## 5. Classificação epistemológica provisória

| Afirmação | Estado documental |
|---|---|
| O repositório registra A_5=√3/2 | Fato documental |
| Os resumos mais recentes afirmam que o máximo é atingido | Fato documental, sem prova anexada |
| Construção completa recuperada | Não |
| Seis cruzamentos próprios verificados | Não demonstrado nos arquivos consultados |
| Seis pontos distintos e ausência de concorrência tripla | Não demonstrado nos arquivos consultados |
| Igualdade do funcional a √3/2 na construção | Não reproduzível com os dados disponíveis |

## 6. Conclusão

O resultado \(A_5=\sqrt3/2\) deve permanecer preservado como afirmação registrada na história da pesquisa, mas seu status de teorema atingido está **pendente de recuperação e auditoria documental**. Esta classificação não afirma que o resultado seja falso; afirma apenas que os artefatos necessários para conferir a prova não foram recuperados nesta etapa.

Nenhuma coordenada ou vetor foi inventado para preencher a lacuna.


## Atualização de 10/12/2026 — construção recuperada

A lacuna de dados geométricos foi resolvida: a construção original foi recuperada do registro da conversa de 09/12/2026. Consulte demonstracao_A5_construcao_exata.md para os seis vértices, vetores, seis pares de cruzamento, parâmetros exatos, pontos e cálculo angular. O script verificável está em verificadores/verificar_A5.py.

A classificação provisória da Seção 5 deve ser atualizada à luz desse documento: a construção completa foi recuperada e os seis cruzamentos próprios, pontos distintos e senos foram derivados simbolicamente nesta etapa. A execução do script no repositório em checkout limpo ainda é uma pendência de reprodução computacional, não uma pendência dos dados geométricos.
