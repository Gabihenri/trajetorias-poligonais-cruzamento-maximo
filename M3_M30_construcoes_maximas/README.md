# Construções de cruzamento máximo — M=3 a M=30

## Resultado auditado

O arquivo `construcao_geral_resultados_M3_M30.csv` registra uma construção inteira para cada M consecutivo de 3 a 30. Em todos os 28 casos, o número de cruzamentos próprios entre pares não consecutivos coincide com

\[
Q(M)=\frac{(M-1)(M-2)}2.
\]

Os cruzamentos são todos distintos. Portanto, cada construção atinge o limite combinatório de pares não consecutivos para o respectivo M. O maior caso registrado é M=30, com 406 cruzamentos distintos.

## Reprodução independente

Execute:

```bash
python verificar_construcoes.py
```

O verificador regenera deterministicamente os 28 casos a partir do gerador, recalcula as interseções com `fractions.Fraction`, verifica a interioridade estrita e a distinção dos pontos, e confere todos os metadados do CSV.

Saída auditada:

```
AUDITORIA M3-M30 APROVADA
28 casos regenerados deterministicamente.
Todos os pares não consecutivos cruzam propriamente.
Todos os pontos de cruzamento são distintos (Fraction exato).
Contagens verificadas: Q(M)=(M-1)(M-2)/2, de M=3 a M=30.
```

## Parâmetros e proveniência

- D=1000 em todos os casos.
- Semente-base: 20261206; a semente efetiva de cada M é base + M.
- Uma tentativa por caso (`search_trials=1`).
- O gerador usa pontos perturbados de uma parábola e permuta os índices dos vértices na ordem pares seguida da ordem ímpares.
- O verificador confirma o resultado computacionalmente; a justificativa estrutural geral da construção deve ser apresentada separadamente como prova matemática, não inferida apenas da tabela.

## Limite do resultado

Este diretório trata exclusivamente da **contagem combinatória de cruzamentos**. Não calcula nem certifica o funcional angular a(P), os supremos A_M, nem a fórmula geral angular. Coordenadas grandes também não são evidência de otimalidade angular.


## Demonstração geral para todo M

Foi acrescentada a demonstração [demonstracao_geral_existencia_M_todo.md](demonstracao_geral_existencia_M_todo.md), agora baseada na construção explícita cúbica. Para todo M≥3, ela fornece coordenadas inteiras X_k=10M³k e Y_k=10M³k²+k³ e prova que todos os Q(M) pares não consecutivos se cruzam propriamente em pontos distintos.

A prova combina: (1) convexidade estrita da curva k↦(k,k²+k³/(10M³)); (2) alternância das extremidades pela permutação par/ímpar; (3) exclusão algébrica da concorrência tripla, separando D₀=0 e D₀≠0 no determinante normalizado.

A família tem coordenadas de tamanho máximo O(M⁵). A demonstração é universal e não depende dos 28 exemplos M3–M30 nem da auditoria finita até M=150. O antigo argumento de escolha racional genérica não é mais necessário para este teorema. O resultado é exclusivamente combinatório e não resolve A_M.


### Verificação computacional auxiliar do lema

O script `verificar_lema_alternancia.py` testa a alternância dos extremos para todos os pares de arestas não consecutivas até um M configurável:

```bash
python verificar_lema_alternancia.py --max-M 500
```

A verificação finita é uma checagem auxiliar. A validade para todo M decorre do lema e dos quatro casos de paridade demonstrados no documento de prova.


## Construção determinística por enumeração racional

Foi adicionado `construcao_deterministica_racional.py`. Dado M≥3, o algoritmo enumera, em ordem determinística, grades racionais cada vez mais finas no cubo |ε_k|<1/4, define y_k=k²+ε_k, aplica a permutação par/ímpar e testa exatamente todos os cruzamentos com `Fraction`. Quando encontra uma escolha válida, multiplica por um denominador comum e devolve vértices inteiros.

Uso:

```bash
python construcao_deterministica_racional.py 8
```

Opcionalmente, `--max-denominator N` limita a busca; sem esse parâmetro, a enumeração prossegue sem limite. A prova de existência no documento geral garante que a busca ilimitada termina: as escolhas válidas contêm um aberto não vazio e a união das grades racionais é densa.

**Limitação computacional:** a enumeração percorre um produto cartesiano de dimensão M+1 e não tem garantia de tempo prático ou complexidade polinomial. O algoritmo é determinístico e teoricamente terminante, mas não é uma fórmula fechada eficiente. O parâmetro `--max-denominator` pode fazer uma execução limitada parar sem encontrar solução; isso não contradiz o teorema.


## Ensaio executado da enumeração racional — 10/12/2026

Foi executada uma reprodução independente do núcleo do script `construcao_deterministica_racional.py` em Python 3.13, com `Fraction` e a mesma ordem de enumeração. Para cada M=3,...,25, a busca encontrou uma solução já na grade de denominador n=5, portanto antes de precisar refinar a grade. O número de tuplas examinadas até a primeira solução foi:

| M | candidatos | M | candidatos | M | candidatos |
|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 11 | 1 | 19 | 1 |
| 4 | 1 | 12 | 1 | 20 | 1.081 |
| 5 | 1 | 13 | 1 | 21 | 3.241 |
| 6 | 1 | 14 | 118 | 22 | 1 |
| 7 | 1 | 15 | 352 | 23 | 1 |
| 8 | 2 | 16 | 1 | 24 | 1.054 |
| 9 | 5 | 17 | 1 | 25 | 3.160 |
| 10 | 1 | 18 | 1 | | |

Em todos esses casos, as soluções foram validadas por interseções racionais estritas e pontos de cruzamento distintos, e o escalonamento devolveu coordenadas inteiras. Este ensaio não substitui a execução do arquivo por meio do comando de reprodução acima: foi uma execução independente do mesmo núcleo algorítmico transcrito do arquivo versionado.

**Limite do ensaio:** a execução em sequência foi interrompida durante M=26 por limite de tempo do ambiente. Não há resultado reportado para M≥26 neste ensaio. Os casos M=3,...,30 do CSV original são um conjunto distinto, previamente auditado pelo verificador próprio. O ensaio confirma que a enumeração racional é prática em parte do intervalo, mas também evidencia crescimento irregular e potencialmente elevado do número de candidatos; não estabelece complexidade polinomial.


## Nova construção explícita cúbica — auditoria finita até M=150

Foi encontrada uma família de dimensão um que substitui a enumeração cartesiana para gerar candidatos:

[
C_k=\left(k,\ k^2+\frac{k^3}{10M^3}\right),\qquad 0\le k\le M.
]

A trajetória visita os pontos na ordem dos índices pares seguida dos ímpares, usando a mesma permutação já demonstrada no lema de alternância. Após multiplicar por (10M^3), as coordenadas são inteiras:

[
X_k=10M^3k,\qquad Y_k=10M^3k^2+k^3.
]

Novo arquivo: [construcao_explicita_cubica.py](construcao_explicita_cubica.py). O verificador calcula cada interseção com `Fraction`, exige interioridade estrita e testa a distinção de todos os pontos.

**Auditoria computacional:** a fórmula foi testada com aritmética racional exata para cada M=3,...,150; todos os pares não consecutivos cruzaram propriamente e todos os pontos foram distintos. Essa checagem é finita e não prova a propriedade para todo M.

**Registro histórico — superado em 10/12/2026:** neste estágio inicial, a não concorrência universal ainda era uma pendência. Ela foi posteriormente provada nos casos D₀=0 e D₀≠0; ver as Seções “Prova do caso degenerado D₀=0” e “Prova do caso não degenerado D₀≠0” abaixo e a demonstração completa em demonstracao_geral_existencia_M_todo.md. A família cúbica agora é a construção explícita universal, não apenas um candidato.

A escala das coordenadas é (10M^3), e os valores absolutos das ordenadas escaladas são O(M^5). Após a prova universal de não concorrência, esse crescimento polinomial pertence a uma construção explícita válida para todo M≥3.


## Redução algébrica da concorrência tripla para a família cúbica

Para a curva parametrizada (C(t)=(t,t^2+\lambda t^3)), a reta-suporte que liga (C(u)) a (C(v)) tem vetor de coeficientes
[
L_{u,v}(\lambda)=
\bigl(u^2-v^2+\lambda(u^3-v^3),\ v-u,\ uv(v-u)[1+\lambda(u+v)]\bigr).
]
Cada linha é da forma (L^{(0)}+\lambda L^{(1)}), e a segunda componente de (L^{(1)}) é zero. Logo, para três retas, o determinante de concorrência é um polinômio
[
D(\lambda)=D_0+\lambda D_1+\lambda^2D_2,
]
sem termo cúbico. Para a construção inteira deste diretório, (\lambda=1/(10M^3)).

Essa identidade reduz a prova universal a mostrar que (D_0+ D_1/(10M^3)+D_2/(100M^6)\ne0) para toda tripla de arestas da permutação par/ímpar com seis extremos distintos. Os coeficientes são inteiros explícitos em seis índices.

**Status histórico — superado em 10/12/2026:** a redução simbólica foi completada pela estimativa |D₂|≤16M⁵ no caso D₀≠0 e pela identidade positiva em gaps no caso D₀=0. A demonstração universal está registrada abaixo e no arquivo demonstracao_geral_existencia_M_todo.md.


## Simplificação adicional do determinante cúbico — 10/12/2026

Para cada uma das três cordas, escreva (s_i=u_i+v_i), (p_i=u_iv_i), (q_i=s_i^2-p_i). Após dividir a linha de coeficientes da reta por (v_i-u_i), a linha normalizada é

\[
(-s_i-\lambda q_i,\ 1,\ p_i(1+\lambda s_i)).
\]

Como a segunda coluna é constante, o determinante pode ser escrito diretamente como

\[
D(\lambda)=(x_2-x_1)(z_3-z_1)-(x_3-x_1)(z_2-z_1),
\]

com (x_i=-s_i-\lambda q_i) e (z_i=p_i+\lambda p_is_i). Portanto,

\[
D(\lambda)=D_0+\lambda D_1+\lambda^2D_2,
\]

onde

\[
D_0=-(s_1-s_2)(p_3-p_1)+(s_1-s_3)(p_2-p_1),
\]

\[
D_1=(s_1+s_2+s_3)D_0,
\]

\[
D_2=(q_2-q_1)(p_3s_3-p_1s_1)-(q_3-q_1)(p_2s_2-p_1s_1).
\]

Em particular, a expressão assume a forma compacta

\[
\boxed{D(\lambda)=D_0[1+\lambda(s_1+s_2+s_3)]+\lambda^2D_2.}
\]

Essa identidade foi obtida por expansão simbólica e conferida por substituição exata em um caso racional. Ela melhora a redução anterior: o termo linear não é independente do termo constante. Para a escolha (\lambda=1/(10M^3)), a condição de não concorrência finita continua sendo (D(\lambda)\ne0).

**Registro histórico — superado:** a identidade compacta foi seguida pela prova dos dois casos. O sinal correto do termo linear é positivo: D(λ)=D₀[1+λ(s₁+s₂+s₃)]+λ²D₂. Ver a prova completa nas seções finais deste README.


## Auditoria estrutural do caso degenerado — 10/12/2026

A expressão reduzida foi conferida novamente por expansão simbólica. O sinal correto do termo linear é **positivo**:
\[
D(\lambda)=D_0[1+\lambda(s_1+s_2+s_3)]+\lambda^2D_2.
\]
A versão anterior deste README continha uma caixa-resumo com sinal negativo, em contradição com a expansão imediatamente anterior; esta correção elimina a inconsistência.

Uma observação útil: para três cordas arbitrárias com seis extremos distintos, a condição simultânea \(D_0=D_2=0\) pode ocorrer. Exemplo de emparelhamento dos extremos \((0,5),(1,4),(2,3)\). Portanto, não é válido tentar provar a não concorrência cúbica para todas as triplas de cordas arbitrárias; é essencial explorar a estrutura particular das arestas da trajetória par/ímpar.

Para as arestas da permutação par/ímpar, foi feita uma busca exata por triplas de arestas com seis extremos distintos, para cada M=3,...,79. Não foi encontrada nenhuma tripla com \(D_0=D_2=0\). Esta é evidência computacional finita, não uma demonstração para todo M. Uma tentativa ampliada até M=200 foi interrompida por limite de execução e não produziu resultado aproveitável.

**Próxima redução:** caracterizar algebricamente os pares de índices das arestas da permutação par/ímpar e provar que a configuração de três cordas não pode realizar a degenerescência simultânea. Depois, tratar separadamente o caso \(D_0\ne0\), no qual ainda pode haver cancelamento em \(\lambda=1/(10M^3)\).


## Prova do caso degenerado \(D_0=0\) — 10/12/2026

Este caso agora está fechado para quaisquer três cordas que se cruzem duas a duas e tenham seis extremos distintos. Ordenando os seis extremos e renomeando as cordas pelo primeiro extremo, a alternância par a par força o emparelhamento
\[
(a,d),\ (b,e),\ (c,f),\qquad a<b<c<d<e<f.
\]
(As três cordas precisam cruzar duas a duas; não se trata de três pares arbitrários.)

Introduza os intervalos positivos
\[
x=b-a,\ y=c-b,\ z=d-c,\ w=e-d,\ v=f-e.
\]
A expressão do coeficiente constante reduz-se a
\[
D_0=v y(w-xz/y)+wy(w+x+y+z)
=v(wy-xz)+wy(w+x+y+z).
\]
Portanto, se \(D_0=0\),
\[
v(xz-wy)=wy(w+x+y+z),
\]
e, em particular, \(xz-wy>0\) e
\[
v=\frac{wy(w+x+y+z)}{xz-wy}.
\]
Substituindo essa relação na expressão de \(D_2\) e simplificando exatamente, resulta
\[
\boxed{
D_2=
\frac{wxyz(w+x)(w+z)(x+y)(y+z)(w+x+y+z)}
{(xz-wy)^2}>0.
}
\]
Todos os fatores são estritamente positivos. Assim, para qualquer \(\lambda>0\),
\[
D(\lambda)=D_0[1+\lambda(s_1+s_2+s_3)]+\lambda^2D_2
=\lambda^2D_2>0.
\]
Logo, **três cordas mutuamente cruzantes com seis extremos distintos não podem ser concorrentes quando \(D_0=0\) e \(\lambda>0\)**. Isso fecha integralmente o primeiro dos dois casos da prova da família cúbica.

A derivação foi obtida por substituição algébrica simbólica nas variáveis dos cinco intervalos; a expressão final é uma identidade racional exata. O caso restante é \(D_0\ne0\), no qual ainda é necessário excluir
\[
D_0[1+\lambda(s_1+s_2+s_3)]+\lambda^2D_2=0
\]
para λ=1/(10M³). A prova subsequente demonstra que não há concorrência para todo M≥3.

**Correção de escopo de uma observação anterior:** o emparelhamento \((0,5),(1,4),(2,3)\), citado anteriormente como exemplo de degenerescência para cordas arbitrárias, é aninhado e não representa três cordas que se cruzam duas a duas. Ele não é um contraexemplo relevante para esta prova. A análise atual usa explicitamente a alternância par a par.


## Prova do caso não degenerado `D₀≠0` — 10/12/2026

O caso restante da prova de não concorrência tripla também está fechado. Para três cordas mutuamente cruzantes com seis extremos distintos, sejam seus extremos inteiros u_i,v_i∈{0,...,M}, e defina s_i=u_i+v_i, p_i=u_iv_i, q_i=s_i²−p_i. O determinante normalizado é

\[
D(λ)=D₀(1+λS)+λ²D₂,\qquad S=s₁+s₂+s₃,
\]

\[
D₂=(q₂−q₁)(p₃s₃−p₁s₁)−(q₃−q₁)(p₂s₂−p₁s₁).
\]

Como 0≤s_i≤2M, 0≤q_i≤4M² e 0≤p_is_i≤2M³, seguem

\[
|q_j−q_i|≤4M²,\qquad |p_js_j−p_is_i|≤2M³.
\]

Cada um dos dois produtos que compõem D₂ tem módulo no máximo 8M⁵; pela desigualdade triangular,

\[
\boxed{|D₂|≤16M⁵.}
\]

Além disso, D₀ é inteiro. Se D₀≠0, então |D₀|≥1. Para λ=1/(10M³),

\[
|λ²D₂|≤\frac{16M⁵}{100M⁶}=\frac{4}{25M}<1,
\]

enquanto S≥0 implica |D₀(1+λS)|≥1. Portanto, o termo quadrático não pode cancelar o termo principal e D(λ)≠0.

Combinando este argumento com a identidade estritamente positiva do caso D₀=0, conclui-se que **nenhuma tripla de cordas mutuamente cruzantes, com seis extremos distintos, é concorrente para λ=1/(10M³)**. A prova vale para todo M≥3 e é mais forte que a necessidade específica das arestas da permutação par/ímpar.

### Conclusão para a família cúbica

A família C_k=(k,k²+k³/(10M³)), visitada na ordem par/ímpar, tem convexidade estrita e alternância das extremidades. A prova acima exclui concorrências triplas entre quaisquer três cordas mutuamente cruzantes com seis índices distintos. Assim, todos os cruzamentos entre pares de arestas não consecutivas são distintos: se dois cruzamentos coincidissem, as três retas-suporte correspondentes seriam concorrentes; no caso de duas arestas compartilharem um extremo, a convexidade estrita impede que as duas retas distintas passem pelo mesmo vértice da curva. Logo, a família cúbica é uma construção explícita inteira que realiza Q(M)=(M−1)(M−2)/2 cruzamentos próprios distintos para todo M≥3.

**Classificação:** prova matemática universal da construção explícita cúbica; não apenas auditoria finita até M=150. As coordenadas inteiras são X_k=10M³k e Y_k=10M³k²+k³, com crescimento máximo O(M⁵). Resultado exclusivamente combinatório; não implica qualquer conclusão sobre o funcional angular A_M.


## Refinamento da escala das coordenadas — 10/12/2026

A constante lambda=1/(10M^3) da primeira versão não é essencial. A estimativa universal |D2|<=16M^5 permite escolher n=ceil(5M^(5/2)) e lambda=1/n, pois |lambda^2 D2|<=16/25<1. Para D0=0, a identidade positiva de D2 vale para todo lambda>0. As coordenadas inteiras passam a X_k=nk, Y_k=nk^2+k^3, com máximo O(M^(9/2)), em vez de O(M^5). A prova detalhada está em refinamento_coordenadas_O_M_9_2.md. Não se afirma que o expoente 9/2 seja ótimo.


## Refinamento da constante na escala — 10/12/2026

A estimativa de D2 melhora de 16M^5 para 12M^5: q=u²+uv+v² pertence a [0,3M²], e ps=uv(u+v) pertence a [0,2M³]. Assim |D2|<=12M^5. Basta n=ceil(4M^(5/2)), λ=1/n, pois |λ²D2|<=3/4<1. As coordenadas são X_k=nk, Y_k=nk²+k³. O expoente permanece O(M^(9/2)); a constante do parâmetro cai de 5 para 4. Ver refinamento_coordenadas_O_M_9_2.md.
