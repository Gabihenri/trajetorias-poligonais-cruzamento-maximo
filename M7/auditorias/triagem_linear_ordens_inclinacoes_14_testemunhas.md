# Ordens de inclinação: triagem linear e testemunhas racionais

## Escopo

Na dualidade (L_i:y=t_i x-z_i), para uma ordem fixa dos sete (t_i), a condição de que todos os cruzamentos não consecutivos estejam dentro dos cinco segmentos internos é um sistema de desigualdades lineares estritas em (z_1,ldots,z_7), depois de escolher qual dos dois vértices extremos fica à esquerda em cada segmento.

Para cada segmento interno (i=2,ldots,6), escolhe-se um dos dois vizinhos como extremo inferior (x_{i,ell}) e o outro como extremo superior (x_{i,u}). Impõem-se, para todo (j\notin\{i-1,i,i+1\}),
[
x_{ij}-x_{i\ell}>0,\qquad x_{iu}-x_{ij}>0,
\quad x_{ij}=\frac{z_i-z_j}{t_i-t_j}.
]
São 40 desigualdades lineares estritas (20 cruzamentos internos, cada um com duas desigualdades). Como o sistema é homogêneo em (z), a viabilidade estrita pode ser testada numericamente impondo margem comum 1.

## Resultado exploratório

Foi feita triagem por programação linear das 2.520 ordens com (t_1<t_3), testando até (2^5=32) escolhas de orientação por ordem. A busca encontrou soluções para 14 ordens. As outras 2.506 não tiveram solução numérica encontrada em nenhuma orientação.

**Isso não é ainda um teorema de impossibilidade para as 2.506 ordens.** A exclusão exige certificados exatos de Farkas (ou outra demonstração combinatória). O resultado deve ser tratado como triagem computacional, não como classificação global.

## Quatorze testemunhas racionais

A tabela dá a ordem crescente dos rótulos na coordenada (t) e as coordenadas (z=(z_1,\ldots,z_7)). Em cada linha, os valores foram perturbados racionalmente para eliminar concorrências triplas sem perder as 40 desigualdades estritas.

| Ordem crescente de (t) | (z_1,z_2,z_3,z_4,z_5,z_6,z_7) |
|---|---|
| 1,2,3,4,5,6,7 | (1/10000,1/2500,25009/10000,1251/625,1801/400,10009/2500,60049/10000) |
| 1,6,5,4,3,2,7 | (1/10000,1/2500,-189991/10000,-1249/625,-3999/400,-9991/2500,60049/10000) |
| 1,7,2,3,4,5,6 | (1/10000,1/2500,80009/10000,1251/625,7603/1200,10009/2500,-59951/10000) |
| 1,7,6,5,4,3,2 | (1/10000,1/2500,-114991/10000,-1249/625,-2999/400,-9991/2500,-59951/10000) |
| 2,1,7,6,5,4,3 | (1/10000,1/2500,300009/10000,3126/625,6401/400,7509/2500,30049/10000) |
| 2,7,1,6,5,4,3 | (1/10000,1/2500,480009/10000,3126/625,11201/400,7509/2500,30049/10000) |
| 4,5,6,1,7,2,3 | (1/10000,1/2500,130009/10000,-3124/625,-18799/400,-7491/2500,-29951/10000) |
| 4,5,6,7,1,2,3 | (1/10000,1/2500,130009/10000,-3124/625,-18799/400,-7491/2500,-29951/10000) |
| 5,6,1,7,2,3,4 | (1/10000,1/2500,52509/10000,1251/625,-6399/400,-7491/2500,-29951/10000) |
| 5,6,7,1,2,3,4 | (1/10000,1/2500,52509/10000,1251/625,-6399/400,-7491/2500,-29951/10000) |
| 6,1,7,2,3,4,5 | (1/10000,1/2500,250009/10000,1251/625,18001/400,-7491/2500,-29951/10000) |
| 6,7,1,2,3,4,5 | (1/10000,1/2500,130009/10000,1251/625,10801/400,-7491/2500,-29951/10000) |
| 7,1,2,3,4,5,6 | (1/10000,1/2500,62509/10000,1251/625,2301/400,10009/2500,-79951/10000) |
| 7,1,6,5,4,3,2 | (1/10000,1/2500,-189991/10000,-1249/625,-3999/400,-9991/2500,-79951/10000) |

## Verificação exata das testemunhas

Para cada linha, (t_i) é a posição do rótulo (i) na ordem indicada. Com as frações da tabela:
- as 40 desigualdades de interioridade são estritas;
- os 35 determinantes (E_{ijk}) são não nulos, logo não há concorrência tripla;
- todas as inclinações são distintas.

Os extremos livres das retas (L_1) e (L_7) podem ser escolhidos além do conjunto finito de cruzamentos, completando a trajetória com todos os 15 cruzamentos não consecutivos.

## Próxima etapa necessária

Construir certificados exatos de inviabilidade para as ordens rejeitadas. Uma estratégia é extrair, para cada sistema de orientação inviável, um vetor dual de Farkas e racionalizá-lo; depois verificar exatamente que a combinação não negativa das desigualdades produz uma contradição. Também é necessário agrupar as 14 ordens sob as simetrias legítimas da trajetória, sem confundir órbitas de ordens com componentes conexas.


## Correção de contagem e verificador reproduzível (2026-12-10)

A contagem correta é **40 desigualdades estritas**, não 20: para cada um dos cinco segmentos internos há quatro cruzamentos não consecutivos, e cada cruzamento precisa satisfazer as duas desigualdades que o colocam estritamente entre os extremos do segmento. Portanto, são 5 × 4 × 2 = 40 desigualdades.

O script `M7/verificadores/verificar_14_ordens_racionais.py` reproduz a checagem usando `fractions.Fraction`, sem tolerância numérica. Na validação independente realizada durante a preparação deste registro, as 14 testemunhas passaram: 40 desigualdades estritas e 35 determinantes não nulos por testemunha (560 desigualdades e 490 determinantes no total). A validação foi executada no ambiente de análise desta sessão; não se afirma execução no checkout do repositório nem em CI.

A correção não altera o resultado lógico: há 14 testemunhas racionais válidas para as ordens listadas. As 2.506 ordens restantes continuam sem certificado exato de impossibilidade.
