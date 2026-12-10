# Auditoria de simetria do filtro de 222 assinaturas — M=7

Data: 2026-12-10

## 1. Fontes

- `M7/verificadores/verificar_limite_222_assinaturas.py`
- `M7/63_assinaturas_racionais.csv`
- `M7/demonstracoes/simetria_reversao_ordens_globais.md`
- `M7/auditorias/orbitas_63_assinaturas_simetria.md`

## 2. Ação correta da simetria nas assinaturas

Para a simetria global (reversão da trajetória combinada com reflexão horizontal), a ação sobre os dez determinantes externos é
[
E_{ijk}\longmapsto E_{8-k,,8-j,,8-i}.
]
Os dois sinais de orientação — um pela reversão da ordem dos rótulos e outro pela reflexão horizontal — se cancelam. Logo, a assinatura transfere os sinais sem trocá-los, apenas permutando as posições:
[
135\leftrightarrow357,\quad
136\leftrightarrow257,\quad
137\leftrightarrow157,\quad
146\leftrightarrow247,
]
enquanto (147) e (246) permanecem fixos.

## 3. Auditoria do conjunto de 222 padrões

O verificador `verificar_limite_222_assinaturas.py` enumera 222 padrões que sobrevivem às implicações necessárias codificadas no script. Esse conjunto **não é fechado** sob a involução de simetria: 142 dos seus padrões têm imagem que não pertence aos 222.

Isso não contradiz a simetria geométrica nem invalida o limite como filtro unilateral de condições necessárias. Apenas mostra que o filtro algébrico listado no script não é, isoladamente, uma descrição simétrica completa do conjunto de padrões possíveis. Não se deve chamar os 222 padrões de classes de equivalência.

Ao adicionar as imagens por simetria, o fecho simétrico do filtro contém:
- 364 padrões;
- 10 padrões fixos;
- 177 pares;
- 187 órbitas.

Conferência: (10+2\cdot177=364), e (10+177=187).

## 4. Relação com as 63 testemunhas

As 63 assinaturas racionais do CSV:
- são distintas;
- estão todas entre os 222 padrões do filtro;
- formam um conjunto fechado sob a simetria;
- dividem-se em 36 órbitas: 9 fixas e 27 pares.

Portanto, a simetria das 63 testemunhas está corretamente classificada no documento `orbitas_63_assinaturas_simetria.md). O número 36 refere-se apenas às órbitas efetivamente representadas pelas 63 testemunhas, não ao total de padrões realizáveis.

## 5. Limites das conclusões

1. (222) é a quantidade de padrões sobreviventes às implicações necessárias implementadas no verificador citado; não é uma contagem de padrões realizáveis.
2. (364) é o fecho simétrico desse filtro unilateral; também não é uma contagem de padrões realizáveis.
3. (63) é o número de assinaturas com testemunhas racionais no CSV, e (36) é o número de suas órbitas de simetria.
4. Não se conclui que existam 36 componentes conexas.
5. Não se conclui que as 63 testemunhas esgotem as assinaturas realizáveis.
6. A análise não reexecutou os verificadores geométricos nem as triagens LP globais.

## 6. Método de reprodução

O cálculo combinatório foi feito enumerando os (2^{10}=1024) vetores de sinais, aplicando exatamente as seis implicações implementadas em `verificar_limite_222_assinaturas.py`, e depois aplicando a permutação de posições acima. As 63 linhas do CSV foram lidas diretamente e comparadas com o conjunto enumerado. Não houve aritmética de ponto flutuante nem solução de problemas de otimização.
