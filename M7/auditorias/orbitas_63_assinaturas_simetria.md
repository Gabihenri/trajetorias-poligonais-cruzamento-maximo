# Órbitas de simetria das 63 assinaturas externas — M=7

Data: 2026-12-10  
Fonte: `M7/63_assinaturas_racionais.csv`  
Simetria geométrica: `M7/demonstracoes/simetria_reversao_ordens_globais.md`

## 1. Ação da simetria sobre os determinantes

A simetria global combina a relabelagem (i\mapsto 8-i) com a reflexão horizontal (t\mapsto -t). Para um triplo (i<j<k), a relabelagem leva o conjunto de índices ao triplo ordenado
[
(i,j,k)\longmapsto (8-k,8-j,8-i).
]
A inversão da ordem dos três pontos troca o sinal do determinante orientado; a reflexão (t\mapsto -t) também troca seu sinal. Os dois sinais se cancelam. Portanto, o determinante transformado tem o mesmo sinal do determinante original, agora associado ao triplo refletido:
[
\operatorname{sgn} E_{ijk}\longmapsto
\operatorname{sgn} E_{8-k,,8-j,,8-i}.
]

Para a assinatura externa ordenada pelas colunas
[
(135,136,137,146,147,157,246,247,257,357),
]
a ação permuta as posições conforme a regra acima, sem inverter os sinais.

## 2. Resultado no CSV

A leitura direta das 63 linhas de `M7/63_assinaturas_racionais.csv` produziu:

| Verificação | Resultado |
|---|---:|
| Linhas de dados | 63 |
| Assinaturas distintas | 63 |
| Assinaturas cuja imagem também consta no CSV | 63 |
| Órbitas da involução | 36 |
| Assinaturas fixas | 9 |
| Órbitas de tamanho 2 | 27 |

Conferência: (9+2\cdot27=63) e (9+27=36).

Assim, as 63 assinaturas documentadas formam um conjunto fechado sob a simetria. Modulo essa simetria, são 36 classes de assinaturas, não 63.

## 3. Escopo lógico

- A classificação acima é de assinaturas de sinais dos dez determinantes externos, dentro da normalização crescente.
- As 63 linhas continuam sendo testemunhas racionais distintas no CSV.
- A simetria não produz novas ordens: a ordem crescente é fixa pela involução global.
- As 36 órbitas de assinaturas não devem ser chamadas de componentes conexas do espaço de trajetórias.
- Este cálculo combinatório de sinais não reexecuta nem substitui os verificadores racionais dos 35 determinantes e das condições de interioridade.

## 4. Código reproduzível para a ação nas assinaturas

```python
from csv import DictReader
from pathlib import Path

CSV = Path("M7/63_assinaturas_racionais.csv")
TRIPLES = (
    (1,3,5), (1,3,6), (1,3,7), (1,4,6), (1,4,7),
    (1,5,7), (2,4,6), (2,4,7), (2,5,7), (3,5,7),
)
FIELD = "signature_E135_E136_E137_E146_E147_E157_E246_E247_E257_E357"

def transform(signature):
    result = [None] * len(TRIPLES)
    index = {triple: i for i, triple in enumerate(TRIPLES)}
    for i, triple in enumerate(TRIPLES):
        image = tuple(sorted(8-x for x in triple))
        result[index[image]] = signature[i]
    return "".join(result)

with CSV.open(newline="", encoding="utf-8") as stream:
    signatures = [row[FIELD] for row in DictReader(stream)]

assert len(signatures) == 63
assert len(set(signatures)) == 63
assert all(transform(transform(s)) == s for s in signatures)
assert all(transform(s) in set(signatures) for s in signatures)

representatives = {min(s, transform(s)) for s in signatures}
fixed = sum(s == transform(s) for s in signatures)

assert len(representatives) == 36
assert fixed == 9
print("63 assinaturas; 36 órbitas; 9 fixas; 27 pares.")
```

## 5. Próximo passo

Consolidar uma tabela global dos 1.272 representantes de ordens, identificando separadamente:
1. órbitas com testemunhas racionais;
2. órbitas com certificados duais exatos de inviabilidade;
3. órbitas com apenas resultado de triagem numérica;
4. órbitas sem evidência localizada.

A enumeração não deve repetir a triagem LP anterior. A busca deve começar pelos certificados e registros já existentes no repositório.


## 6. Relação com as 32 orientações de interioridade

A partir das coordenadas racionais de cada linha do CSV, calculei exatamente as abscissas
[
x_{ij}=\frac{z_i-z_j}{t_i-t_j}
]
e comparei, para cada segmento interno (i=2,\ldots,6), as abscissas dos dois vértices adjacentes. Codificando bit 0 quando (x_{i,i-1}<x_{i,i+1}) e bit 1 quando ocorre a desigualdade inversa, **as 63 testemunhas têm o mesmo vetor de orientação ((0,1,0,1,0))**.

A comparação foi feita com frações racionais por multiplicação cruzada de inteiros, sem conversão para ponto flutuante. Portanto, as 63 assinaturas externas documentadas estão todas contidas em uma única das duas orientações viáveis identificadas na classificação das 32 orientações.

A outra orientação viável, ((1,0,1,0,1)), é certificada por uma testemunha primal no verificador `M7/verificadores/verificar_32_orientacoes_ordem_crescente.py`, mas não aparece entre as 63 linhas do CSV.

**Consequência:** a classificação 30/2 das orientações e a tabela de 63 assinaturas são níveis distintos e compatíveis: há duas orientações de interioridade viáveis; o CSV atual documenta 63 assinaturas externas distintas apenas na orientação ((0,1,0,1,0)). Não se deve interpretar as 63 assinaturas como 63 orientações de interioridade.
