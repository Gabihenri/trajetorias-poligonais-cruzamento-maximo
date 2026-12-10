# Comparação dos filtros necessários 222, 166 e 138 — M=7

## Resultado

A auditoria conjunta dos verificadores `verificar_limite_222_assinaturas.py`,
`verificar_limite_166_assinaturas.py` e
`verificar_limite_138_assinaturas.py` mostra que os três filtros são
**aninhados**:

\[
F_{138}\subset F_{166}\subset F_{222}.
\]

As contagens são:
- \(|F_{222}|=222\);
- \(|F_{166}|=166\);
- \(|F_{138}|=138\).

A condição adicional usada no filtro 166 reduz 222 para 166; a condição
adicional do filtro 138 reduz 166 para 138. O filtro 138 é o mais restritivo
dos três atualmente documentados.

## Simetria

A involução global atua nos dez sinais externos por
\[
E_{ijk}\mapsto E_{8-k,8-j,8-i},
\]
sem inverter o sinal. Nenhum dos três filtros unilaterais é fechado sob essa
ação. Ao acrescentar as imagens por simetria, obtemos:

| Filtro | Padrões no filtro | Imagens fora do filtro | Fecho simétrico | Fixos no fecho | Órbitas no fecho |
|---|---:|---:|---:|---:|---:|
| \(F_{222}\) | 222 | 142 | 364 | 10 | 187 |
| \(F_{166}\) | 166 | 86 | 252 | 10 | 131 |
| \(F_{138}\) | 138 | 58 | 196 | 10 | 103 |

A contagem de órbitas usa
\(N_{orb}=(N_{fecho}+N_{fixos})/2\), pois a ação é uma involução.
O fecho é união do filtro com suas imagens, não uma nova condição de
viabilidade.

## Relação com as 63 testemunhas

As 63 assinaturas do CSV foram comparadas individualmente com os três filtros:
- 63/63 pertencem a \(F_{222}\);
- 63/63 pertencem a \(F_{166}\);
- 63/63 pertencem a \(F_{138}\).

O conjunto das 63 permanece fechado sob a simetria e contém 9 assinaturas
fixas e 27 pares, totalizando 36 órbitas. Essa comparação é de padrões de
sinais; não reexecuta os verificadores geométricos das coordenadas.

## Interpretação e limites

1. \(F_{138}\subset F_{166}\subset F_{222}\) é uma inclusão entre conjuntos
   de padrões que sobrevivem a implicações necessárias específicas.
2. Os números 138, 166 e 222 não contam padrões geometricamente realizáveis.
3. Os fechos 196, 252 e 364 são contagens combinatórias após adicionar as
   imagens simétricas; também não são contagens de realizações.
4. A falta de fechamento dos filtros não contradiz a simetria geométrica:
   cada filtro é apenas uma seleção unilateral de implicações necessárias,
   e não uma caracterização completa.
5. As 63 testemunhas não são invalidadas nem revalidadas por esta comparação.

## Reprodução

O script `M7/verificadores/comparar_filtros_222_166_138.py` enumera os
\(2^{10}=1024\) vetores, aplica as implicações codificadas nos três
verificadores, calcula a transformação de simetria e confere as inclusões.
Não usa otimização, ponto flutuante nem testes de realizabilidade.
