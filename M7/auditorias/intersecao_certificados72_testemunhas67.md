# Ação da simetria nos certificados universais e nas testemunhas — M=7

Data: 11/12/2026

## Involução correta

A reversão da ordem dos sete índices envia
`E_ijk` para `E_(8-k,8-j,8-i)`, sem troca de sinal na convenção usada no projeto.

Para as cinco escolhas internas, a reversão troca os dois vizinhos de cada segmento e reverte a ordem dos segmentos. Portanto:
[
(b_2,b_3,b_4,b_5,b_6)\longmapsto
(1-b_6,1-b_5,1-b_4,1-b_3,1-b_2).
]
Ou seja, `bits' = complemento(reverse(bits))`.

## Contagem exata das classes combinadas

Os 72 registros do CSV formam 36 assinaturas distintas e 18 órbitas de assinaturas. Cada uma das 36 assinaturas aparece com os dois vetores de bits `01010` e `10101`.

A involução combinada atua simultaneamente na assinatura e nos bits. Logo:
- há 16 órbitas de orientação interna (32 vetores de bits divididos em pares);
- há 18 órbitas de assinatura;
- o espaço combinado considerado tem **18 × 16 = 288 classes**;
- os 72 registros representam **36 classes combinadas certificadas** (duas por órbita de assinatura);
- restam **252 classes combinadas não cobertas** pelos 72 certificados.

A contagem 252 é uma contagem de classes assinatura–orientação sob a simetria. Não é contagem de geometrias nem de componentes conexas.

## O que os certificados provam

Para cada uma das 18 órbitas de assinatura, os certificados excluem universalmente, para todo conjunto de gaps positivos, as duas escolhas de bits `01010` e `10101` em cada representante de assinatura. Pela simetria, isso corresponde a duas classes combinadas certificadas por órbita.

As outras 14 classes combinadas de orientação por órbita de assinatura permanecem sem cobertura por esses 72 certificados.

Isso **não** prova que qualquer órbita seja geometricamente inviável. Tampouco prova viabilidade das classes não cobertas. Ausência de certificado não é prova de viabilidade; ausência de testemunha não é prova de inviabilidade.

## Reprodutibilidade

Novo verificador de simetria: `M7/verificadores/auditar_simetria_certificados72.py`.

Novo mapa exaustivo das classes combinadas: `M7/verificadores/mapear_orientacoes_certificadas72.py`. Ele enumera os 288 representantes, marca os 36 certificados e grava `M7/dados/mapa_orientacoes_18_orbitas.csv`, com 252 classes restantes.

Ambos os scripts foram incluídos no workflow `.github/workflows/publicacoes-quarto.yml`. A validação remota depende da conclusão da CI correspondente.

## Próxima questão

Investigar as 252 classes combinadas restantes, começando por buscar certificados uniformes para gaps positivos. A triagem numérica fixa pode priorizar casos, mas qualquer conclusão universal exige certificado exato ou prova analítica.
