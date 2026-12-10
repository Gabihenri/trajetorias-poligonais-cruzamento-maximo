# Cobertura da normalização por ordem das inclinações — M=7

## 1. Distinção entre a normalização estudada e a normalização global

Na dualidade utilizada, cada reta primal é escrita como
\[
L_i:\ y=t_i x-z_i,
\]
onde \(t_i\) é sua inclinação. Em uma trajetória admissível, cada par de retas se encontra em um ponto finito: pares consecutivos compartilham um vértice, e pares não consecutivos devem cruzar propriamente. Logo, \(t_i\ne t_j\) para \(i\ne j\); caso contrário, duas retas distintas seriam paralelas, e retas coincidentes violariam a ausência de degeneração/concorrência.

Uma mudança afim horizontal \(x'=\alpha x+\beta\), com \(\alpha\ne0\), altera todas as inclinações por uma transformação afim comum. Escolhendo o sinal de \(\alpha\), podemos impor \(t_1<t_3\); em seguida, uma transformação afim crescente única fixa \(t_1=0\) e \(t_3=1\).

Entre as \(7!\) ordens estritas possíveis dos sete índices, exatamente metade satisfaz \(t_1<t_3\). Portanto, há
\[
\frac{7!}{2}=2.520
\]
classes de ordem a considerar depois dessa escolha de orientação. A normalização já investigada,
\[
0=t_1<t_2<t_3=1<t_4<t_5<t_6<t_7,
\]
é apenas uma dessas 2.520 classes.

## 2. Consequência para a classificação das 63 assinaturas

As 63 testemunhas racionais e a classificação de sinais associada foram construídas na classe particular em que os índices aparecem na ordem crescente das inclinações. Elas demonstram realizações geométricas nessa classe, mas não cobrem automaticamente as outras classes de ordem.

Não se deve multiplicar 63 por 2.520 nem inferir que todas as classes são realizáveis. As condições de interioridade dos segmentos podem eliminar muitas ordens; isso precisa ser provado por análise combinatória/geométrica ou por certificados exatos.

## 3. Próxima redução necessária

Para cada permutação \(\pi\) com \(t_1<t_3\), deve-se estudar as condições
\[
\min(x_{i,i-1},x_{i,i+1})<x_{ij}<\max(x_{i,i-1},x_{i,i+1}),
\quad i=2,\ldots,6,\quad |i-j|\ge2,
\]
onde \(x_{ij}=(z_i-z_j)/(t_i-t_j)\). O objetivo imediato é determinar quais ordens de inclinação são impossíveis apenas pelas condições de interioridade, antes de repetir a análise semialgébrica dos determinantes.

**Estado lógico:** 2.520 é o número de classes de ordem após normalizar a orientação e os valores de \(t_1,t_3\); não é o número de classes geometricamente realizáveis. A exaustividade global permanece aberta.


## Correção de contagem — 2026-12-10

A contagem anterior de 252 ordens estava errada por um fator 10. O número correto é \(7!/2=5040/2=2520\). A condição \(t_1<t_3\) seleciona metade das 7! permutações. Portanto, são 2.520 classes de ordem após fixar a orientação e normalizar \(t_1=0,t_3=1\). Esta correção substitui toda ocorrência de 252 como contagem global.
