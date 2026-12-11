# Ação da simetria nos certificados universais e nas testemunhas — M=7

Data: 11/12/2026

## Involução correta

A reversão da ordem dos sete índices envia
`E_ijk` para `E_(8-k,8-j,8-i)`, sem troca de sinal na convenção usada no projeto.

Para as cinco escolhas internas, a reversão troca os dois vizinhos de cada segmento e também reverte a ordem dos segmentos. Portanto:
[
(b_2,b_3,b_4,b_5,b_6)\longmapsto
(1-b_6,1-b_5,1-b_4,1-b_3,1-b_2).
]
Ou seja, `bits' = complemento(reverse(bits))`.

A transformação é uma involução.

## Resultado da auditoria dos 72 certificados

Aplicando simultaneamente as duas transformações às chaves `(signature,bits)`:

- 72 pares assinatura–orientação distintos;
- 36 assinaturas distintas;
- 18 órbitas de assinaturas;
- os 72 pares são fechados sob a involução combinada;
- todas as 36 assinaturas pertencem ao fecho simétrico do filtro necessário F138.

Cada assinatura tem certificados para os dois vetores de bits `01010` e `10101`. A simetria troca esses vetores.

Os 18 representantes de órbita estão, portanto, entre as 65 órbitas do fecho F138 sem testemunha racional no CSV das 67 testemunhas. Isso é uma correspondência combinatória exata de assinaturas.

## O que os certificados provam — e o que não provam

Para cada um dos 18 tipos de assinatura, os certificados excluem universalmente, para todo conjunto de gaps positivos, as duas orientações internas `01010` e `10101`.

Isso não exclui as outras 30 orientações internas. Logo, **não** prova que qualquer uma das 18 órbitas seja geometricamente inviável. Tampouco reduz as 65 órbitas sem testemunha a 47 órbitas impossíveis.

A interseção literal entre as 72 chaves certificadas e as 67 testemunhas continua sendo zero. A comparação pela simetria também não encontra pares primais coincidentes; as testemunhas existentes ocupam outras assinaturas/orientações.

## Reprodutibilidade

Novo verificador: `M7/verificadores/auditar_simetria_certificados72.py`.

Ele verifica:
1. as 72 chaves distintas;
2. a transformação de sinais dos determinantes;
3. a transformação complementar e reversa dos bits;
4. o fechamento do conjunto de certificados;
5. a pertença das assinaturas ao fecho simétrico de F138;
6. as 18 órbitas de assinaturas.

O verificador foi incluído no workflow `.github/workflows/publicacoes-quarto.yml`. A validação remota depende da conclusão da execução de CI correspondente.

## Próxima questão

Para cada uma dessas 18 órbitas, investigar as 30 orientações internas restantes. Em paralelo, buscar certificados uniformes para outras assinaturas/orientações. Ausência de certificado não é prova de viabilidade; ausência de testemunha não é prova de inviabilidade.
