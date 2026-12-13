# Correção do teste de extensão M8: S7 e S8 são simultaneamente possíveis localmente

## Correção da conclusão experimental anterior

O teste aleatório anterior restringiu por engano os vetores dirigidos de S7 e S8 ao mesmo sentido (ambos aproximadamente (-45^\circ)). Isso não representa o requisito geométrico: a condição angular é módulo (pi), portanto S7 pode ter sentido próximo de (135^\circ) e S8 sentido próximo de (-45^\circ), embora suas direções não orientadas coincidam no limite.

Com a orientação correta, há exemplos em que S7 cruza S3,S4,S5 e S8 cruza S3,S4,S5,S6. Assim, a dificuldade numérica reportada antes não era evidência de obstrução global; era consequência de uma restrição de orientação indevida na busca.

## Exemplo racional exato

Tome (t=3/100) na família local:
[
P_2=(0,0),quad P_3=(1,0),
]
[
P_4=(1/2,-3/100),quad
P_5=(1/2,97/100),quad
P_6=(53/100,-6/100).
]
Escolha:
[
P_7=P_6+(-7/100,8/100)=(46/100,2/100),
]
[
P_8=P_7+(3/10,-28/100)=(76/100,-26/100).
]

Os parâmetros ((s,r)) abaixo indicam, respectivamente, a posição no segmento anterior (S_i) e no segmento novo, com ambos estritamente entre 0 e 1.

### S7 cruza S3, S4 e S5

[
egin{array}{c|cc}
 & s	ext{ em }S_i & r	ext{ em }S_7\
S_3\times S_7 &191/400&3/4\
S_4\times S_7 &418/421&159/421\
S_5\times S_7 &3/700&3/7
end{array}
]

### S8 cruza S3, S4, S5 e S6

[
egin{array}{c|cc}
 & s	ext{ em }S_i & r	ext{ em }S_8\
S_3\times S_8 &337/700&1/14\
S_4\times S_8 &726/745&131/745\
S_5\times S_8 &19/1500&2/15\
S_6\times S_8 &1481/1503&697/3006
end{array}
]
Todas as frações pertencem estritamente a ((0,1)), logo esses sete cruzamentos são próprios.

## Alcance lógico

O exemplo é uma extensão local explícita dos vetores (S_3,ldots,S_6) para (S_7,S_8). Não é ainda uma trajetória M8 admissível completa:
- não verifica os cruzamentos de S7 e S8 com S1 e S2;
- não verifica todos os cruzamentos restantes entre S1,...,S8;
- não verifica distinção global dos pontos de cruzamento nem ausência de concorrências triplas;
- a amostra fixa (t=3/100) não prova uma família assintótica com todas as direções convergindo ao padrão ótimo.

## Consequência metodológica

A alegação anterior de que a extensão local falhava deve ser considerada revogada. O Caso B não pode ser excluído por esse teste. Próximo passo: impor as incidências com S1 e S2 e, em seguida, verificar o conjunto completo de 21 pares não consecutivos, com controle de concorrências e direções.
