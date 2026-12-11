# Cruzamento entre os 72 certificados universais e as 67 testemunhas — M=7

Data: 11/12/2026

## Verificação de conjuntos

Foi feita uma comparação exata das chaves disponíveis nos dois CSVs:

- `certificados_gordan_universais_gaps_72.csv`: 72 pares assinatura–orientação distintos;
- `67_testemunhas_t_crescente.csv`: 67 assinaturas–orientação distintas.

Resultado da interseção literal das chaves `(signature,bits)`: **zero pares em comum**.

O CSV dos certificados contém 36 assinaturas distintas. Essas 36 assinaturas são fechadas pela involução
`E_ijk -> E_(8-k,8-j,8-i)`, formando 18 pares de assinaturas, sem pontos fixos. Cada assinatura aparece nas duas orientações internas registradas no CSV.

## Interpretação

A ausência de interseção literal é coerente com os escopos declarados: os 72 certificados excluem sistemas para gaps arbitrários, enquanto as 67 linhas do outro CSV são testemunhas primais para a configuração fixa de inclinações unitárias. Não se deve, porém, inferir uma correspondência entre as orientações internas dos dois arquivos sem formalizar a ação da involução sobre o vetor `bits`.

A comparação também **não** prova que os 72 certificados cubram 18 das 65 órbitas sem testemunha. Para afirmar isso, seria necessário estabelecer a transformação completa de cada par assinatura–orientação e relacioná-la à enumeração F138, preservando a convenção de orientação.

## Consequência para a próxima etapa

Manter separados:
1. cobertura por testemunhas primais em `t=(0,1,2,3,4,5,6)`;
2. exclusões duais universais para todos os gaps positivos;
3. órbitas do fecho F138 sem testemunha documentada.

Próximo avanço rigoroso: formalizar e verificar a ação da simetria nas cinco escolhas de orientação, para então cruzar as classes sem misturar convenções.
