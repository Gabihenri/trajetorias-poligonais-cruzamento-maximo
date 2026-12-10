# Certificados universais de Gordan para 72 pares — M=7

Data: 10/12/2026  
Branch: `integracao/quarto-publicacoes`

## Resultado

Foram obtidos **72 certificados racionais universais de Gordan** para pares assinatura–orientação que estavam entre os 323 sistemas excluídos numericamente na configuração fixa (t=(0,1,2,3,4,5,6)).

Cada certificado prova que o respectivo sistema das 50 desigualdades estritas é inviável para **toda sequência de inclinações estritamente crescentes**, isto é, para quaisquer gaps (d_1,ldots,d_6>0), com (t_1=0) e (t_{i+1}=t_i+d_i).

Os 72 pares foram inicialmente identificados porque admitiam um mesmo vetor dual não negativo em 11 configurações amostradas. Essa observação serviu apenas para selecionar candidatos. A conclusão universal vem da verificação algébrica exata, não da amostragem.

## Construção algébrica

Seja (A(d)) a matriz (50\times7) das desigualdades normalizadas (A(d)z>0): 40 linhas de interioridade e 10 linhas de sinais dos determinantes externos.

Para cada linha (i), foi construído um polinômio (q_i(d)), não nulo e com coeficientes não negativos, tal que (B_i(d)=q_i(d)A_i(d)). Como (d_j>0), temos (q_i(d)>0). Assim, (A(d)z>0) implicaria (B(d)z>0).

Para cada um dos 72 pares, o CSV fornece um vetor constante racional (mu) com:
[
mu\geq0,\qquad \sum_{i=1}^{50}\mu_i=1,\qquad \mu^T B(d)\equiv0.
]
Em todos os 72 casos, o suporte de (mu) tem exatamente quatro linhas, cada uma com peso (1/4).

Definindo (lambda_i(d)=q_i(d)mu_i), obtemos (lambda(d)\geq0), (lambda(d)\ne0) e (lambda(d)^TA(d)\equiv0). Se existisse (z) com (A(d)z>0), então (0=lambda(d)^TA(d)z>0), contradição. Pelo teorema de alternativas de Gordan, cada um desses 72 sistemas é inviável para todo (d\in\mathbb R_{>0}^6).

## Verificação exata

O verificador reconstrói simbolicamente as 50 linhas, limpa os denominadores linha a linha e confere, com aritmética exata do SymPy:
- os 72 pares assinatura–orientação;
- a normalização dos vetores (mu);
- as escalas (q_i) como polinômios não nulos com coeficientes não negativos;
- as sete identidades polinomiais (mu^TB(d)=0) para cada certificado.

A rotina algébrica foi reproduzida localmente com SymPy e aritmética exata: **72 certificados verificados; 504 identidades polinomiais exatas**. O script publicado ainda não foi executado em GitHub Actions.

Reprodução:
```bash
python M7/verificadores/verificar_gordan_universais_gaps_72.py
```
Dependência: `sympy`.

## Arquivos

- Dados: `M7/certificados_gordan_universais_gaps_72.csv`.
- Verificador: `M7/verificadores/verificar_gordan_universais_gaps_72.py`.

## Escopo e limites

1. O resultado cobre **72 dos 323 pares** anteriormente excluídos na configuração igualmente espaçada.
2. Para esses 72 pares, a inviabilidade está provada para todas as inclinações estritamente crescentes.
3. Os outros 251 pares não são classificados por este resultado. Não se pode inferir que sejam viáveis ou inviáveis para gaps arbitrários.
4. As 69 testemunhas viáveis já documentadas para inclinações fixas não são alteradas por este certificado.
5. A verificação foi executada localmente durante a preparação deste artefato. Não se afirma execução em GitHub Actions.

**Classificação:** prova exata e universal para os 72 pares certificados; nenhuma conclusão universal para os 251 pares restantes.
