# M=6 — registro de candidato reportado com \(a(P)=0.86598\)

Data do registro recuperado: 09/12/2026.  
Estado: candidato histórico preservado; construção original não reproduzível com a precisão recuperada.

## 1. Afirmação histórica

Foi reportada uma trajetória de seis segmentos com valor aproximado
\[
a(P)=0.86598,
\]
descrita como admissível. O registro recuperado fornece sete vértices arredondados a três casas:
\[
\begin{aligned}
P_0&=(1.937,4.680),\\
P_1&=(-1.636,-2.154),\\
P_2&=(0.413,1.765),\\
P_3&=(3.301,-2.787),\\
P_4&=(0.413,1.763),\\
P_5&=(8.455,2.098),\\
P_6&=(-4.014,1.576).
\end{aligned}
\]
As direções reportadas foram \(242.4^\circ,62.4^\circ,302.4^\circ,122.4^\circ,2.4^\circ,182.4^\circ\). A descrição geométrica informal foi a de três blocos de grampo quase antiparalelos, espaçados de \(60^\circ\).

## 2. Teste crítico da precisão publicada

Os vértices acima são arredondados. Ao tratá-los como coordenadas exatas com três casas decimais, os parâmetros de interseção calculados para alguns pares não consecutivos ficam fora do intervalo aberto \((0,1)\). Exemplos:
- para o par (1,3), o parâmetro no segundo segmento é aproximadamente \(-0.00000775\);
- para (1,4), o parâmetro no segundo segmento é aproximadamente \(1.00020629\);
- para (2,4), os parâmetros são aproximadamente \(0.99972017\) e \(1.00019854\);
- para (2,5), o parâmetro no segundo segmento é aproximadamente \(-0.00013292\).

Isso não prova que a construção original era inválida: os desvios são compatíveis com arredondamento de coordenadas muito próximas de configurações-limite. Prova, porém, que **as coordenadas arredondadas não constituem uma testemunha admissível** e não podem ser usadas para certificar \(a(P)=0.86598\).

## 3. Dados que faltam para validação

- [ ] Recuperar as coordenadas originais com precisão integral, antes do arredondamento.
- [ ] Recuperar os seis vetores completos ou os sete vértices com precisão suficiente.
- [ ] Resolver os dez sistemas de interseção e registrar os vinte parâmetros.
- [ ] Provar que todos os parâmetros pertencem estritamente a \((0,1)\).
- [ ] Registrar os dez pontos de cruzamento e provar que são distintos.
- [ ] Calcular os dez senos angulares e identificar o mínimo.
- [ ] Recuperar o código ou o método que produziu o candidato.
- [ ] Verificar se o valor 0.86598 é arredondamento de um valor exato ou apenas aproximação numérica.

## 4. Separação de resultados M=6

Este candidato é distinto do experimento aleatório de 1.000 trajetórias de 06/12/2026, cuja melhor trajetória inteira realiza os dez cruzamentos, mas tem \(a(P)\approx0.642113810283\). Não misturar os dois registros.

Também não se deve inferir que \(A_6=0.86598\): uma construção específica forneceria apenas um limite inferior, depois de validada. O valor ótimo \(A_6\) permanece em aberto.

## 5. Classificação epistemológica

| Afirmação | Estado |
|---|---|
| Foi reportado candidato com \(a(P)=0.86598\) | Registro histórico |
| Vértices arredondados foram recuperados | Sim |
| Coordenadas originais com precisão integral | Não recuperadas |
| Os vértices arredondados formam trajetória admissível | Não; o teste dos parâmetros mostra violações |
| Construção original admissível | Pendente de dados completos |
| \(A_6=0.86598\) | Não demonstrado |
