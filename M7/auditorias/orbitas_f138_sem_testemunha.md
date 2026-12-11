# Órbitas de F138 ainda sem testemunha racional documentada — M=7

Data: 2026-12-10  
Base: `M7/verificadores/verificar_limite_138_assinaturas.py`,  
`M7/67_testemunhas_t_crescente.csv` e a involução de simetria global.

## Objetivo

Separar, dentro do fecho simétrico do filtro necessário F138, as órbitas que já possuem uma testemunha racional no CSV das 63 assinaturas daquelas que ainda não possuem testemunha documentada nesse conjunto. Esta etapa organiza o próximo alvo de busca; não classifica as órbitas restantes como inviáveis.

## Cálculo combinatório

O filtro F138 é definido pelas oito implicações codificadas em
`verificar_limite_138_assinaturas.py). A enumeração dos 1024 vetores de dez sinais dá:

- `|F138| = 138`;
- fecho por simetria `F138 ∪ T(F138)`: 196 padrões;
- órbitas no fecho: 103;
- assinaturas no CSV atualizado: 67, pertencentes ao fecho simétrico de F138 e fechadas sob T;
- órbitas cobertas pelo CSV atualizado: 38;
- órbitas do fecho sem representante no conjunto das 67 testemunhas: **65**.

A involução é aplicada sem inverter sinais:
[
T(E_{ijk})=E_{8-k,8-j,8-i}.
]
Cada órbita tem tamanho um ou dois. Os representantes abaixo são o menor elemento lexicográfico de cada par, usando a codificação textual `-` e `+`.

## Os 65 representantes ainda não cobertos

```text
+++++++++-
++++++-++-
++++++--++
++++++--+-
+++++-++++
+++++-++-+
+++++--+++
+++++--+-+
+++++----+
+++-++-+-+
+++-++-+--
+++-++---+
+++-++----
+++-+--+++
+++-+--+-+
+++-+--+--
+++-+----+
+++-+-----
+++--+---+
+++--+----
+++------+ 
+++-------
++-++++++-
++-+++++-+
++-+++++--
++-+++-++-
++-+++-+-+
++-+++-+--
++-+++--+-
++-+++---+
++-+++----
++-++-++--
++-++--+--
++-++-----
+-+++++++-
+-++++-++-
+-++++--+-
+-+++-++-+
+-+++--+-+
+-+++----+
+-+-++-++-
+-+-++--+-
+-+-+--+-+
+-+-+----+
+-+--+--+-
+-+--+---+
+-+--+----
+-+------+ 
+-+-------
+--++++++-
+--+++++--
+--+++-++-
+--+++-+--
+--+++--+-
+--+++----
+---++-++-
+---++-+--
+---++--+-
+---++----
+----+--+-
+----+----
--+++-++--
--+++--+--
--+++-----
--+-+--+--
--+-+-----
--+-------
```

## Interpretação lógica

“Sem testemunha” significa somente que a assinatura não aparece entre as 63 linhas do CSV nem como imagem de simetria dessas linhas. Não significa:
- que o padrão seja geometricamente impossível;
- que o sistema de desigualdades de interioridade seja inviável;
- que exista certificado de Gordan;
- que o CSV seja exaustivo.

O filtro F138 também é unilateral: seu fecho simétrico é uma organização de padrões que sobrevivem às implicações necessárias e suas imagens, não uma caracterização suficiente de realizabilidade.

## Reprodução e verificações

O novo script `M7/verificadores/orbitas_f138_sem_testemunha.py`:
1. enumera os 1024 padrões e reconstrói F138 pelas oito implicações;
2. calcula o fecho e as órbitas pela involução;
3. lê o CSV e confere 67 assinaturas distintas, pertencentes a F138 ou à sua imagem pela involução, e fechadas por simetria;
4. produz os 65 representantes restantes.

A enumeração independente usada para preparar esta tabela foi executada em JavaScript nesta sessão, com strings de sinais e transformação explícita da involução. O script Python foi criado para reprodução, mas **não foi executado nesta sessão**. Não houve busca de novas coordenadas, otimização, certificado de inviabilidade ou repetição da triagem LP global.

## Próxima etapa

Escolher uma ou mais das 67 órbitas e procurar testemunhas racionais com um procedimento direcionado às desigualdades de interioridade e aos sinais externos. Cada candidato deve ser validado por determinantes exatos e pelas 25 desigualdades orientadas das cadeias. Se a busca não encontrar testemunha, isso continuará sendo apenas ausência de busca bem-sucedida, salvo se for produzido certificado matemático de inviabilidade.
