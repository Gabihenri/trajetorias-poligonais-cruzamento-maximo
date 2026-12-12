# M17 — dossiê de candidato e estado de certificação

Atualização: 12/12/2026. **Classificação: candidato computacional; ainda não é teorema.**

## Configuração

17 retas-suporte
\[
L_i:\ -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/18,\quad i=1,\ldots,17.
\]

Offsets racionais, na ordem:
\[
(c_1,\ldots,c_{17})=
\left(0,-1,\frac{164877}{10^6},-1,\frac{164877}{10^6},-1,
\frac{164877}{10^6},-1,\frac{164877}{10^6},-1,
\frac{117257}{500000},-\frac{999999987}{10^9},
\frac{220371}{500000},-\frac{59381}{100000},
\frac{231299}{250000},-\frac{45811}{10^6},1\right).
\]

Vértices internos: \(P_i=L_i\cap L_{i+1}\), para \(i=1,\ldots,16\). Os extremos livres foram escolhidos com parâmetros \(t=-10\) em \(L_1\) e \(t=10\) em \(L_{17}\), na parametrização \(X_i(t)=c_i n_i+t d_i\), onde \(n_i=(-\sin\theta_i,\cos\theta_i)\) e \(d_i=(\cos\theta_i,\sin\theta_i)\).

## Resultados efetivamente verificados nesta etapa

1. O polinômio \(m(a)=a^6-6a^4+9a^2-3\), para \(a=2\cos(\pi/18)\), foi confirmado como polinômio mínimo irredutível sobre \(\mathbb Q\).
2. Foram construídos os 680 determinantes correspondentes às triplas de suportes. A simplificação simbólica exata não encontrou determinante identicamente nulo. O menor valor absoluto numérico observado foi aproximadamente \(1.2216004070\times10^{-8}\), para a tripla (índices iniciados em 1) \((1,8,12)\). A conclusão algébrica de não nulidade deve ser reproduzida por um verificador independente antes de ser tratada como certificado publicado.
3. A fórmula do parâmetro de interseção foi reconstruída:
\[
t_{ij}=\frac{c_i\cos(\theta_j-\theta_i)-c_j}
{\sin(\theta_j-\theta_i)}.
\]
4. As 210 comparações de ordenação interior passaram em avaliação numérica de alta precisão. A menor folga observada foi aproximadamente 4.4082566321.
5. Nos suportes extremos, os parâmetros dos cruzamentos não adjacentes ficaram numericamente em \([-2.9238045,2]\) e \([-2.9196709,2.7474775]\), respectivamente, dentro dos intervalos definidos pelos vértices adjacentes e pelos extremos livres.

## Lacunas que impedem a promoção a teorema

- As 210 desigualdades de ordenação ainda não têm certificado rigoroso de sinal por intervalos racionais ou método algébrico equivalente.
- As 30 condições associadas aos suportes extremos também não têm certificado rigoroso registrado.
- O teste de não nulidade dos 680 determinantes precisa estar em um script independente, executável do zero, com saída reproduzível e hash.
- Não há ainda verificador M17 versionado nem auditoria independente do conjunto completo.

## Consequência matemática condicional

A cota superior geral dá \(A_{17}\leq\sin(\pi/9)\). Se a configuração acima for certificada como admissível, suas direções garantem \(a(P)=\sin(\pi/9)\), e então \(A_{17}=\sin(\pi/9)\), com máximo atingido. **Essa conclusão permanece condicional até o fechamento das lacunas listadas.**

## Regra de continuidade

Não declarar M17 como teorema, não alterar o estado para “concluído” e não confundir avaliações numéricas com certificados. Próxima tarefa: implementar um verificador independente que use aritmética algébrica exata/intervalar racional para todas as condições e executá-lo integralmente.
