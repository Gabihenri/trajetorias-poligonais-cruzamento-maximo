# M=13 — redução dual por determinantes

## Objetivo

Registrar uma identidade algébrica exata que conecta as condições de interioridade dos cruzamentos à orientação dos pontos duais. Esta nota não afirma a inviabilidade exata dos offsets nem determina o valor de A_13.

## Modelo dual

Fixadas as direções uniformes θ_i=(i−1)π/14, i=1,...,13, escrevemos as retas-suporte como L_i:y=m_i x+b_i, após rotação dos eixos, com m_1<...<m_13.

Para i<j, seja s_ij=(b_j−b_i)/(m_j−m_i). Geometricamente, s_ij é a inclinação da corda Q_iQ_j, onde Q_i=(m_i,b_i).

## Identidade de média ponderada

Para quaisquer i<j<k:

s_ik = ((m_j−m_i)s_ij + (m_k−m_j)s_jk)/(m_k−m_i).

A identidade segue de b_k−b_i=(b_j−b_i)+(b_k−b_j) e m_k−m_i=(m_j−m_i)+(m_k−m_j). Como os dois pesos são positivos, s_ik está entre s_ij e s_jk, ou coincide com eles quando as inclinações são iguais.

## Determinante de orientação

Defina E_ijk=(m_j−m_i)(b_k−b_i)−(m_k−m_i)(b_j−b_i). Então

E_ijk=(m_j−m_i)(m_k−m_i)(s_ik−s_ij).

Para i<j<k, o fator multiplicativo é positivo. Portanto, sgn(E_ijk)=sgn(s_ik−s_ij). Esta identidade permite traduzir comparações de inclinações de cordas em sinais de determinantes. Ela é uma ferramenta para procurar subconjuntos incompatíveis de orientações, mas, isoladamente, não produz uma contradição global.

## Auditoria estrutural do LP de offsets

O script M13/scripts/auditoria_offsets_lp.py enumera as 2^13=8192 escolhas de orientação dos 13 segmentos. Para cada escolha, impõe:

- 11 desigualdades para os cruzamentos do primeiro segmento, todos de um mesmo lado do vértice adjacente;
- 11 desigualdades para o último segmento;
- para cada um dos 11 segmentos internos, 10 cruzamentos não consecutivos, cada qual sujeito a duas desigualdades de interioridade.

Total: 11+11+11·10·2=242 desigualdades lineares em 14 variáveis (13 offsets e a margem comum).

A normalização da margem estritamente positiva para δ≥1 é justificada pela homogeneidade: se uma solução tem margem δ₀>0, multiplicar todos os offsets e a margem por 1/δ₀ preserva as desigualdades e normaliza a margem para 1. Fixar c₁=0 remove a liberdade de translação comum dos offsets.

## Limites da conclusão

A auditoria estrutural confirma a contagem e a forma das restrições codificadas. A execução SciPy/HiGHS registrada em M13/auditoria_numerica_offsets_igualdade.md não encontrou orientação estritamente viável, mas isso continua sendo evidência numérica em ponto flutuante, não certificado algébrico de Farkas.

Mesmo uma prova de impossibilidade para as direções uniformes fixas não excluiria, por si só, uma sequência de trajetórias admissíveis cujas direções variem e se aproximem da configuração uniforme. Assim, o valor exato de A_13, sua atingibilidade e a existência de uma família-limite permanecem em aberto.

## Próxima tarefa matemática

Usar os sinais de E_ijk e a identidade de média ponderada para procurar um subconjunto pequeno de condições de interioridade que seja incompatível com a ordem m_1<...<m_13, ou construir certificados duais exatos para cada orientação do sistema linear. Qualquer certificado deve ser verificável em aritmética exata no campo real ciclotômico apropriado; não substituir por arredondamentos numéricos.