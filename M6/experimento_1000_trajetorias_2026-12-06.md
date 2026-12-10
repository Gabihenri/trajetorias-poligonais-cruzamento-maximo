# M=6 — experimento de 1.000 trajetórias inteiras (06/12/2026)

## 1. Objetivo e natureza

Foi registrado um experimento computacional com 1.000 trajetórias de seis segmentos, procurando configurações com muitos cruzamentos próprios entre pares não consecutivos. Para seis segmentos existem dez pares não consecutivos:
\[
(1,3),(1,4),(1,5),(1,6),(2,4),(2,5),(2,6),(3,5),(3,6),(4,6).
\]
Este experimento é uma busca por trajetórias com muitos cruzamentos. Ele não determina \(A_6\), não otimiza diretamente \(a(P)\) e não deve ser confundido com a construção separada reportada com \(a(P)=0.86598\).

## 2. Estatística das 1.000 trajetórias

| Cruzamentos próprios | Quantidade |
|---:|---:|
| 0 | 132 |
| 1 | 232 |
| 2 | 224 |
| 3 | 182 |
| 4 | 107 |
| 5 | 58 |
| 6 | 44 |
| 7 | 11 |
| 8 | 6 |
| 9 | 3 |
| 10 | 1 |
| **Total** | **1.000** |

A média registrada foi 2,37 cruzamentos próprios por trajetória. Uma trajetória, identificada como tentativa 912, atingiu os dez cruzamentos possíveis. O tempo informado foi 0,055 s; o registro recuperado não esclarece hardware, implementação, nem se esse tempo corresponde à execução total ou a uma etapa.

## 3. Melhor trajetória registrada: tentativa 912

\[
\begin{aligned}
P_0&=(-902,111),&P_1&=(937,-416),\\
P_2&=(-653,582),&P_3&=(-152,-424),\\
P_4&=(-343,990),&P_5&=(-929,-387),\\
P_6&=(-207,757).
\end{aligned}
\]
Os seis vetores são obtidos por diferenças consecutivas. Todos os dez pares não consecutivos cruzam propriamente. Os parâmetros e pontos exatos, calculados por aritmética racional, são:

| Par | \(t\) | \(u\) | Interseção exata |
|---|---|---|---|
| (1,3) | \(162155/528669\) | \(332464/528669\) | \((-59552131/176223,-26773426/528669)\) |
| (1,4) | \(958315/2499689\) | \(588615/2499689\) | \((-492378193/2499689,-227566526/2499689)\) |
| (1,5) | \(254649/2841125\) | \(1911074/2841125\) | \((-2094395239/2841125,10656756/167125)\) |
| (1,6) | \(164334/1242155\) | \(930051/2484310\) | \((-818213584/1242155,51275187/1242155)\) |
| (2,4) | \(770687/1028821\) | \(549771/1028821\) | \((-261387053/1028821,341156090/1028821)\) |
| (2,5) | \(1293238/1387129\) | \(479050/1387129\) | \((-756508547/1387129,713605860/1387129)\) |
| (2,6) | \(1077821/1269758\) | \(908079/1269758\) | \((-261986072/634879,273723015/634879)\) |
| (3,5) | \(187782/1279393\) | \(516268/1279393\) | \((-741364847/1279393,555698034/1279393)\) |
| (3,6) | \(191937/649738\) | \(763125/1299476\) | \((-328118477/649738,92529447/324869)\) |
| (4,6) | \(457801/619706\) | \(1091611/1239412\) | \((-181635303/619706,192287635/309853)\) |

Todos os vinte parâmetros estão estritamente entre 0 e 1. Os dez pontos são dois a dois distintos. Como os vértices e parâmetros são racionais, essas verificações são exatas.

## 4. Funcional angular desta trajetória

\[
a(P)=\min_{|i-j|\ge2}
\frac{|\det(v_i,v_j)|}{\|v_i\|\|v_j\|}
\approx 0.6421138102830419.
\]
O mínimo ocorre no par (4,6). Os dez senos absolutos são:

| Par | Seno absoluto |
|---|---:|
| (1,3) | 0.737695759393 |
| (1,4) | 0.915778482192 |
| (1,5) | 0.992413373220 |
| (1,6) | 0.959970955089 |
| (2,4) | 0.768191840323 |
| (2,5) | 0.987516887955 |
| (2,6) | 0.999996954041 |
| (3,5) | 0.760707987122 |
| (3,6) | 0.854736614496 |
| (4,6) | 0.642113810283 |

Esta trajetória realiza o número máximo combinatório de cruzamentos próprios, mas não é uma boa testemunha para maximizar \(a(P)\). Maximizar o número de cruzamentos e maximizar a separação angular mínima são objetivos diferentes.

## 5. Limitações de proveniência

O registro recuperado não contém código-fonte original do gerador, semente aleatória, intervalo ou distribuição usada para sortear coordenadas, política de rejeição, nem os arquivos CSV/JSON/PNG originais mencionados na conversa. O tempo informado também não tem especificação de hardware ou escopo.

O verificador M6/verificadores/verificar_experimento_1000.py valida a trajetória 912 e as contagens registradas, mas não reproduz o sorteio das 1.000 trajetórias. Não se deve afirmar reprodutibilidade integral até recuperar o gerador e sua semente.

## 6. Classificação epistemológica

| Afirmação | Estado |
|---|---|
| Uma trajetória inteira de seis segmentos realiza os dez cruzamentos próprios | Verificado exatamente neste registro e no script |
| Os dez pontos são distintos | Verificado exatamente |
| \(a(P)\) da trajetória 912 é aproximadamente 0,642113810283 | Calculado a partir dos vetores inteiros |
| A distribuição foi registrada para 1.000 trajetórias | Registro histórico recuperado |
| O experimento aleatório é reproduzível integralmente | Não; gerador e semente ausentes |
| \(A_6=0.86598\) ou qualquer outro valor ótimo | Não demonstrado por este experimento |
| Valor ótimo \(A_6\) | Em aberto |
