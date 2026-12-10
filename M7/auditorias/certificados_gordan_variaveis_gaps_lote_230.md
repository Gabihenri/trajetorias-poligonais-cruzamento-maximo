# Registro técnico — certificados de Gordan com gaps variáveis (M=7)

- Data do resultado: 10/12/2026
- Branch de registro: `integracao/quarto-publicacoes`
- Escopo: classificação de inviabilidade de sistemas de sinais de determinantes externos combinados com condições de interioridade, sob inclinações estritamente crescentes.
- Estado deste registro: resultado algébrico comunicado a partir da execução local; artefatos brutos da execução ainda precisam ser incorporados para reprodução independente integral.

## 1. Contexto matemático

Na normalização dual para sete retas,
[
Q_i=(t_i,z_i),qquad L_i:y=t_i x-z_i,
]
adota-se
[
t_1=0,qquad t_{i+1}=t_i+d_i,qquad d_i>0quad(i=1,ldots,6).
]
Logo,
[
(t_1,ldots,t_7)=(0,d_1,d_1+d_2,ldots,d_1+cdots+d_6).
]

As variáveis de realização são (z=(z_1,ldots,z_7)). Para cada assinatura externa de sinais e orientação interna, as condições consideradas formam um sistema estrito homogêneo
[
A(d)z>0,
]
com 50 desigualdades lineares em (z): 40 condições de interioridade e 10 condições correspondentes aos determinantes externos.

A lista ordenada dos dez determinantes externos é
[
	exttt{KEYS}=(135,136,137,146,147,157,246,247,257,357).
]
Para (i<j<k), usa-se
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i).
]
A assinatura externa especifica os sinais exigidos para esses dez determinantes. A orientação interna especifica, para cada segmento interno (i=2,ldots,6), qual das duas ordenações dos cruzamentos adjacentes é imposta. A convenção de codificação das orientações é a mesma dos arquivos preexistentes de M=7; não se deve reinterpretar os bits sem consultar esses arquivos.

## 2. Normalização das linhas e certificado

Para cada linha (A_i(d)), foi escolhido um fator de escala (q_i(d)), obtendo
[
B_i(d)=q_i(d)A_i(d).
]
Os fatores foram construídos para serem polinômios não nulos com coeficientes não negativos. Portanto, para todo (dinmathbb R_{>0}^6),
[
q_i(d)>0,
]
e a multiplicação linha a linha preserva o sentido da desigualdade estrita.

Um certificado universal consiste em um vetor racional constante (muinmathbb Q_{geq0}^{50}) tal que
[
sum_{i=1}^{50}mu_i=1,
qquad
mu^TB(d)equiv0
]
como identidade polinomial nas seis variáveis (d_1,ldots,d_6).

Definindo (lambda_i(d)=q_i(d)mu_i), temos (lambda(d)geq0), (lambda(d)
eq0) e
[
lambda(d)^TA(d)equiv0.
]
Se existisse (z) com (A(d)z>0), então
[
0=lambda(d)^TA(d)z>0,
]
uma contradição. Assim, cada certificado prova a inviabilidade do sistema para **todo** vetor de gaps estritamente positivos, e não apenas para uma amostra ou para gaps iguais.

## 3. Descoberta e validação do lote de 230

Foi realizada uma busca numérica por vetores duais não negativos para os sistemas associados aos 323 pares assinatura–orientação que haviam sido classificados como numericamente inviáveis na configuração fixa
[
(t_1,ldots,t_7)=(0,1,2,3,4,5,6).
]
A busca com gaps variáveis produziu 230 candidatos.

A etapa numérica teve função exclusiva de descoberta de candidatos. Cada candidato foi então racionalizado e submetido à verificação simbólica exata das identidades polinomiais. O resultado comunicado da execução foi:

- candidatos encontrados: **230**;
- certificados que passaram na verificação simbólica exata: **230**;
- falhas na verificação exata: **0**;
- certificados com suporte de tamanho 4: **213**;
- certificados com suporte de tamanho 6: **17**;
- sistemas dentre os 323 que ainda não receberam certificado por este procedimento: **93**.

Os suportes indicam as posições das linhas com peso dual não nulo. Os números acima descrevem a saída da execução local registrada; não são uma inferência a partir de amostragem. A prova de cada caso está na identidade polinomial exata verificada após a racionalização.

## 4. Relação com os 72 certificados publicados anteriormente

Já existe no repositório o lote anterior de 72 certificados universais, documentado em:

- `M7/certificados_gordan_universais_gaps_72.csv`;
- `M7/verificadores/verificar_gordan_universais_gaps_72.py`;
- `M7/auditorias/certificados_gordan_universais_gaps_72.md`.

O novo lote de 230 foi descrito na execução como incluindo os 72 anteriores, o que sugeriria 158 certificados adicionais. Entretanto, a comparação elemento a elemento entre as chaves (assinatura, orientação) do novo lote e o CSV de 72 **ainda não foi registrada como verificação independente neste commit**. Portanto, não se deve tratar 158 como contagem auditada de novos casos até que essa comparação seja executada sobre os dois conjuntos de dados.

Se a inclusão for confirmada, a cobertura combinada será de 230 dos 323 pares, restando 93 sem certificado por esses métodos. Mesmo nesse cenário, os 93 casos restantes não são classificados como viáveis: ausência de certificado encontrado não prova viabilidade.

## 5. Relação com a classificação de dependências constantes

O resultado anterior sobre dependências lineares constantes entre as dez linhas externas mostrou que a matriz racional (Cinmathbb Q^{49	imes10}) tem posto 9 e núcleo unidimensional, gerado por
[
(-1,0,1,0,0,-1,0,0,0,1)^T,
]
correspondente à identidade
[
-E_{135}+E_{137}-E_{157}+E_{357}=0.
]
Esse resultado esgota apenas o mecanismo de dependências constantes que usam exclusivamente as dez linhas externas. Ele não exclui certificados que combinem linhas externas e de interioridade, nem pesos dependentes dos gaps.

O lote de 230 é relevante justamente por investigar certificados com as 50 linhas do sistema e escalas polinomiais dependentes dos gaps. Não contradiz a classificação anterior: amplia a classe de mecanismos investigados.

## 6. O que este resultado prova — e o que não prova

### Provado pelos certificados validados

Para cada um dos 230 pares efetivamente listados no conjunto de dados da execução, a identidade racional-polynomial exata e as escalas positivas implicam inviabilidade do respectivo sistema para qualquer (d_i>0).

### Não provado por este resultado

1. Não há classificação universal dos 93 pares restantes.
2. Não se conclui que os 93 sejam viáveis.
3. Não se conclui que os 323 sistemas esgotem, por si só, todos os tipos globais geométricos possíveis; o escopo depende da enumeração e das reduções de simetria documentadas nos estudos anteriores.
4. Não se prova, apenas com este lote, a exaustividade global de (M=7) nem qualquer fórmula geral para (A_M).
5. A descoberta numérica dos candidatos não é a prova; a prova é a identidade exata verificada para cada certificado.

## 7. Artefatos ainda necessários para reprodução integral

O resultado foi registrado com detalhe matemático suficiente para explicar o mecanismo e o alcance, mas a reprodução independente ainda exige versionar os artefatos efetivamente usados na execução:

- [ ] CSV completo dos 230 certificados, com assinatura, orientação, suporte e pesos racionais.
- [ ] Script de descoberta ou, no mínimo, script determinístico de reconstrução dos candidatos.
- [ ] Verificador independente que reconstrua as 50 linhas, escalas (q_i(d)), vetores (mu) e confira todas as identidades.
- [ ] Relatório de execução com versão do Python/SymPy, comando, contagens e saída integral.
- [ ] Comparação automatizada entre as 230 chaves e as 72 chaves já publicadas, demonstrando ou refutando a inclusão.
- [ ] Hashes dos arquivos de entrada e saída para identificar exatamente o lote validado.

Até que esses itens sejam incorporados e executados a partir do repositório, este documento deve ser lido como **registro técnico detalhado de resultado local validado**, e não como pacote computacional plenamente reproduzível já publicado.

## 8. Comandos de reprodução existentes e futuros

O verificador antigo dos 72 certificados pode ser executado por:

```bash
python M7/verificadores/verificar_gordan_universais_gaps_72.py
```

Esse comando verifica somente o lote de 72 já publicado. Ele **não verifica os 230**. Um futuro verificador do lote de 230 deverá ter nome e comando próprios e não deverá sobrescrever nem substituir o verificador antigo.

## 9. Classificação epistemológica

| Afirmação | Classificação |
|---|---|
| 230 candidatos encontrados na busca local | Resultado computacional de descoberta |
| 230 identidades verificadas simbolicamente após racionalização | Verificação algébrica exata, conforme registro da execução |
| Inviabilidade universal dos 230 sistemas correspondentes | Consequência matemática exata dos certificados |
| 158 novos em relação aos 72 anteriores | Pendente de comparação formal dos conjuntos |
| 93 restantes sem certificado por este procedimento | Estado da busca, não prova de viabilidade |
| Exaustividade global de (M=7) | Não estabelecida por este resultado |

---
