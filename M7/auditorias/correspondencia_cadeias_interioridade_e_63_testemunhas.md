# Auditoria da correspondência cadeias–interioridade e alcance da errata — M=7

## 1. Escopo da correção anterior

A errata `M7/auditorias/errata_testemunha_L1_U4_L2_positivo.md` invalida uma testemunha específica, construída com parâmetros que satisfazem os limites de (c), mas não os sinais orientados das cinco cadeias. Ela não invalida automaticamente as 63 testemunhas armazenadas em `M7/63_assinaturas_racionais.csv`.

É necessário separar:
- compatibilidade dos limites de (c);
- positividade dos 25 determinantes orientados das cinco cadeias;
- não nulidade dos dez determinantes externos;
- realização geométrica da trajetória.

## 2. Correspondência exata entre as cadeias e a interioridade

Para as retas duais (L_i:y=t_i x-z_i), com inclinações estritamente crescentes, vale
[
x_{ij}-x_{ik}
=\frac{E_{ijk}}{(t_i-t_j)(t_i-t_k)}.
]
O cruzamento de (L_i) com (L_j) está estritamente entre os vértices (L_i\cap L_{i-1}) e (L_i\cap L_{i+1}) se, e somente se,
[
E_{i,i-1,j}E_{i,i+1,j}>0,
]
pois ((t_i-t_{i-1})(t_i-t_{i+1})<0).

Para (i=2,\ldots,6) e (j\notin\{i-1,i,i+1\}), são 20 condições. Os pares de determinantes envolvidos são exatamente os triplos com ao menos um par de índices consecutivos. Esses são os 25 determinantes organizados nas cinco cadeias orientadas.

Logo, sob a ordem fixa (t_1<\cdots<t_7), a positividade dos 25 termos orientados das cadeias é equivalente às 20 condições de interioridade dos cinco segmentos internos. Não é uma aproximação nem uma inferência estatística.

## 3. Auditoria das 63 testemunhas existentes

O verificador `M7/verificadores/verificar_63_testemunhas.py` reconstrói os 35 determinantes diretamente das coordenadas racionais, confere a ordem, os 25 termos orientados das cadeias e os sinais dos dez determinantes externos.

O verificador `M7/verificadores/verificar_interioridade_63.py` confere, com `fractions.Fraction`, as 20 condições de interioridade por testemunha (1.260 desigualdades no total).

O documento `M7/demonstracoes/interioridade_geometrica_63_testemunhas.md` explica ainda como estender os dois segmentos externos, escolhendo seus extremos livres além dos cruzamentos finitos requeridos.

**Alcance lógico:** se os dois verificadores passam sobre o CSV atual, as 63 linhas são testemunhas geométricas válidas para a classe de ordem crescente, com 15 pares não consecutivos cruzando propriamente e sem concorrências triplas. Isso prova pelo menos 63 assinaturas realizáveis nessa classe. Não prova exaustividade global nem classificação das componentes conexas.

## 4. Conclusão da revisão

- A testemunha isolada recentemente rejeitada continua rejeitada.
- As 63 testemunhas anteriores constituem um conjunto distinto e possuem verificadores específicos de interioridade.
- As cinco cadeias não deixam condição de interioridade de fora na classe de inclinações crescentes.
- A investigação de exaustividade ainda precisa considerar as outras classes de ordem das inclinações e a viabilidade global das assinaturas.

## 5. Próximo passo técnico

Executar os dois verificadores sobre a versão atual do CSV, preservando a saída integral. Depois, auditar a construção dos extremos livres dos segmentos (S_1) e (S_7) e testar se as 63 assinaturas são distintas também após a identificação de simetrias geométricas. Não confundir quantidade de assinaturas com quantidade de componentes conexas.
