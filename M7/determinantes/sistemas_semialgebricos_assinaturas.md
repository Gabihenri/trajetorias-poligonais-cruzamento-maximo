# Sistemas semialgébricos por assinatura externa — M=7

## O que já existia antes desta etapa

A auditoria anterior já havia derivado:
- os seis determinantes externos dependentes de c, seus coeficientes negativos e suas seis raízes;
- os quatro determinantes externos independentes de c;
- os dois limites inferiores e sete superiores provenientes das cadeias;
- o critério necessário e suficiente de intervalo aberto para c, com os outros oito parâmetros fixos.

Portanto, não se deve repetir essas derivações como se fossem inéditas. O que faltava era reuni-las sistematicamente para cada escolha de sinais externos e comparar todos os limites.

## Construção do sistema por assinatura

Uma assinatura externa é um vetor
[
sigma=(sigma_{135},sigma_{136},sigma_{137},sigma_{146},
sigma_{147},sigma_{157},sigma_{246},sigma_{247},
sigma_{257},sigma_{357})in{-1,+1}^{10},
]
com condições (sigma_{ijk}E_{ijk}>0). Há (2^{10}=1024) vetores de sinais a considerar.

Para cada assinatura, o verificador intersecao_intervalos_c.py separa:
- limites inferiores e superiores das 9 desigualdades das cadeias dependentes de c;
- limites inferiores/superiores dos 6 determinantes externos dependentes de c;
- condições independentes de c, incluindo os 16 termos constantes das cadeias e os 4 determinantes externos independentes de c.

A interseção dos intervalos abertos é não vazia se, e somente se, cada limite inferior for estritamente menor que cada limite superior. O novo gerador constrói todas essas diferenças simbolicamente para cada assinatura.

## Novo artefato

M7/verificadores/classificar_sistemas_assinaturas.py:
- percorre os 1024 vetores de sinais;
- chama a rotina de construção dos limites;
- gera as comparações cruzadas L<U para cada sistema;
- preserva as 20 condições independentes de c;
- informa a estrutura de cada sistema, sem alegar viabilidade.

Executar a partir da raiz:
```bash
python M7/verificadores/classificar_sistemas_assinaturas.py
```

## Resultado da enumeração estrutural reproduzida

A enumeração das 1024 assinaturas foi reproduzida com SymPy. Em cada assinatura foram confirmados 20 termos independentes de c e 15 limites dependentes de c. O número de comparações cruzadas inferiores-superiores varia conforme a quantidade de limites inferiores:

| Inferiores | Superiores | Comparações por assinatura | Assinaturas |
|---:|---:|---:|---:|
| 2 | 13 | 26 | 16 |
| 3 | 12 | 36 | 96 |
| 4 | 11 | 44 | 240 |
| 5 | 10 | 50 | 320 |
| 6 | 9 | 54 | 240 |
| 7 | 8 | 56 | 96 |
| 8 | 7 | 56 | 16 |

Total: **49.664 comparações cruzadas** geradas para os 1.024 sistemas.

A distribuição é estrutural: os seis determinantes externos dependentes de c escolhem, independentemente no nível combinatório, se acrescentam um limite inferior ou superior; os quatro sinais externos independentes de c multiplicam cada classe por 16. Não é uma contagem de assinaturas realizáveis.

Foi adicionado M7/testes/test_assinaturas_estrutura.py, que verifica a distribuição, as 20 condições constantes, os 15 limites e os seis coeficientes externos. A lógica do teste foi reproduzida em sessão SymPy e passou. **O pytest do repositório ainda não foi executado.**

## Limite lógico e status

**Importante:** gerar 1024 sistemas não equivale a resolver sua viabilidade. Nesta etapa, não há certificado de existência ou impossibilidade para qualquer assinatura geral. Para isso, ainda é necessário resolver as condições semialgébricas nos parâmetros p,q,r,s,v,h,a,b, ou produzir testemunhas e certificados rigorosos.

Também permanecem fora desta redução as 20 condições de interioridade dos segmentos internos e a prova de equivalência entre os sinais dos determinantes e os cruzamentos próprios nos segmentos finitos.

## Próximos passos

1. Executar os dois verificadores e corrigir qualquer divergência.
2. Reduzir as comparações cruzadas por fatoração e pelas hipóteses de ordem.
3. Usar as 20 condições constantes e as comparações de limites para eliminar assinaturas impossíveis com certificados.
4. Para as candidatas restantes, obter testemunhas racionais ou provas de existência.
5. Incorporar as condições de interioridade e verificar a geometria dos segmentos.


## Resultado da enumeração estrutural — auditoria complementar

A lógica de construção foi executada com SymPy após pré-computar os determinantes, evitando fatorações repetidas. Foram percorridas as 1024 assinaturas e confirmados, em cada uma:
- 20 condições independentes de c;
- 15 limites lineares dependentes de c;
- número de comparações igual ao produto entre a quantidade de limites inferiores e superiores.

Distribuição observada:

| Limites inferiores | Limites superiores | Comparações por assinatura | Assinaturas |
|---:|---:|---:|---:|
| 2 | 13 | 26 | 16 |
| 3 | 12 | 36 | 96 |
| 4 | 11 | 44 | 240 |
| 5 | 10 | 50 | 320 |
| 6 | 9 | 54 | 240 |
| 7 | 8 | 56 | 96 |
| 8 | 7 | 56 | 16 |

Total: **49.664 comparações cruzadas** geradas estruturalmente.

Foram também reproduzidas as autoverificações estruturais do construtor: 25 termos de cadeia, 2 limites inferiores e 7 superiores das cadeias, 10 determinantes externos, 6 coeficientes externos não nulos e duas assinaturas extremas com contagens (2,13,20) e (8,7,20).

**Limite de execução:** a primeira implementação do gerador mostrou custo excessivo por refatorar repetidamente determinantes e diferenças. Ela foi otimizada para pré-computar expressões e não fatorar todas as comparações durante a enumeração. A lógica otimizada foi executada em sessão SymPy e passou nos testes estruturais; a execução do arquivo Python diretamente no ambiente do repositório ainda deve ser repetida. Esses números não são contagens de assinaturas viáveis: são apenas a distribuição combinatória de limites e comparações.


## Otimização do gerador e teste direto

O gerador foi revisado para pré-computar, uma única vez, os 25 termos das cadeias, os dez determinantes externos, seus coeficientes em c e suas partes constantes. A enumeração não executa mais fatorações dentro do laço das 1024 assinaturas. O programa também passou a verificar internamente a distribuição esperada e o total de 49.664 comparações.

O teste de regressão foi ajustado para importar e chamar diretamente `all_signatures()` e `build_system()` do gerador versionado, em vez de duplicar sua lógica. A mesma lógica otimizada foi reproduzida em sessão SymPy e confirmou os números acima. **Ainda falta executar o arquivo versionado e o pytest no ambiente do repositório**; portanto, a validação de execução independente permanece aberta.
