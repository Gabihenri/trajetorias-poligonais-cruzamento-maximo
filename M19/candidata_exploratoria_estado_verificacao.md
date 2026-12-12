# M19 — candidata exploratória e estado da verificação

**Classificação: candidata computacional; ainda não é teorema.**

Data: 12/12/2026  
Branch: `integracao/quarto-publicacoes`

## Objetivo

A cota geral fornece
\[
A_{19}\leq \sin(\pi/10).
\]
A construção abaixo usa 19 suportes com direções
\[
\theta_i=(i-1)\pi/20,\quad i=1,\ldots,19,
\]
e equações
\[
L_i:\ -\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]
Se os segmentos consecutivos entre interseções adjacentes forem admissíveis, o menor seno angular entre segmentos não consecutivos será \(\sin(\pi/10)\), atingindo a cota.

## Offsets candidatos

Os decimais abaixo são interpretados como racionais exatos:

\[
\begin{aligned}
(c_1,\ldots,c_{19})=(&0,-2.0002173,0.31148301,-1.9927603,0.29839817,\\
&-2.02791376,0.29105912,-1.99968357,0.3026742,-2.00485254,\\
&0.33445253,-1.99229475,0.51963967,-1.9566011,0.9074325,\\
&-1.11969173,1.85908737,-0.07660003,1.98449975).
\end{aligned}
\]

## Verificações já realizadas

1. **Triplas de suportes:** foram examinadas as \(\binom{19}{3}=969\) triplas. Para cada uma, o determinante da matriz aumentada das três retas foi construído simbolicamente em SymPy usando \(\sin(k\pi/20)\), \(\cos(k\pi/20)\) e offsets racionais. Nenhum dos 969 determinantes simplificou a zero. Isso verifica ausência de concorrência tripla no cálculo algébrico efetuado; ainda falta publicar um certificado independente legível ou um verificador reproduzível.

2. **Ordenação nos suportes interiores:** foram avaliadas 272 condições de que cada suporte não adjacente cruze o segmento entre as duas interseções adjacentes. Todas apresentaram o sinal estrito esperado em avaliação numérica de alta precisão. A menor margem em valor absoluto observada para o produto de diferenças foi aproximadamente 153.38. **Esses sinais ainda não foram certificados por intervalos racionais**, portanto não devem ser citados como prova.

3. **Extremos:** a parametrização de cada suporte é
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)+t(\cos\theta_i,\sin\theta_i),
\]
com parâmetro de interseção
\[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}{\sin(\theta_j-\theta_i)}.
\]
A avaliação numérica indica que no primeiro suporte todos os cruzamentos exigidos ficam entre \(t=-10\) e o vértice \(L_1\cap L_2\); no último suporte, todos ficam entre o vértice \(L_{18}\cap L_{19}\) e \(t=10\). As comparações dos extremos também precisam de certificação exata/intervalar.

## Próximas tarefas obrigatórias

- Construir intervalos racionais certificados para os valores trigonométricos \(\sin(k\pi/20)\) e \(\cos(k\pi/20)\).
- Certificar os sinais das 272 desigualdades de ordenação.
- Certificar os 969 determinantes como não nulos com margens intervalares explícitas.
- Certificar as comparações dos extremos e a inclusão estrita dos cruzamentos nos segmentos finitos.
- Criar um verificador independente, reproduzível, com saída de contagens, margens e hash.
- Só então concluir \(A_{19}=\sin(\pi/10)\), atualizar o índice mestre e promover a candidata a resultado provado.

## Cuidado de interpretação

A ausência de determinantes nulos em uma simplificação simbólica e a aprovação numérica das ordenações são evidências computacionais fortes, mas a documentação atual não contém ainda o certificado completo de sinais. Não classificar M19 como resolvido, não atualizar o índice mestre como teorema e não fazer merge em `main`.
