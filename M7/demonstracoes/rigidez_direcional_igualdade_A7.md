# M=7 — rigidez direcional necessária no caso de atingibilidade

## Hipótese de igualdade

Suponha que exista uma trajetória admissível de sete segmentos com a(P)=sqrt(2)/2. Os quatro segmentos ímpares S1,S3,S5,S7 são dois a dois não consecutivos. Suas quatro direções módulo pi têm separação angular projetiva pelo menos pi/4.

Como os quatro intervalos cíclicos entre essas direções somam pi, todos precisam ser exatamente pi/4. Após uma rotação angular comum e uma escolha de orientação, as direções ímpares são necessariamente
\[\theta_1=0,\quad\theta_3=\pi/4,\quad\theta_5=\pi/2,\quad\theta_7=3\pi/4\pmod\pi.\]

Esta condição é necessária, não suficiente.

## Restrições induzidas sobre as direções pares

Escreva \(\theta_i\in[0,\pi)\). Como a(P) >= sqrt(2)/2, cada par não consecutivo deve ter distância angular projetiva pelo menos pi/4.

- S2 é não consecutivo com S5 e S7. A interseção das duas condições de distância dá \(\theta_2\in[0,\pi/4]\).
- S4 é não consecutivo com S1 e S7. Daí \(\theta_4\in[\pi/4,\pi/2]\).
- S6 é não consecutivo com S1 e S3. Daí \(\theta_6\in[\pi/2,3\pi/4]\).

Além disso, S2,S4,S6 são dois a dois não consecutivos; logo
\[d_\pi(\theta_2,\theta_4),\ d_\pi(\theta_2,\theta_6),\ d_\pi(\theta_4,\theta_6)\geq\pi/4.\]
Como os três intervalos acima estão ordenados e contidos em [0,3pi/4], essas condições equivalem a
\[\theta_4-\theta_2\geq\pi/4,\quad\theta_6-\theta_4\geq\pi/4.\]
A terceira desigualdade decorre das duas primeiras.

## Consequência

Qualquer maximizador, se existir, deve satisfazer o sistema angular
\[
\begin{aligned}
&\theta_1=0,\quad\theta_3=\pi/4,\quad\theta_5=\pi/2,\quad\theta_7=3\pi/4,\\
&0\leq\theta_2\leq\pi/4,\\
&\pi/4\leq\theta_4\leq\pi/2,\\
&\pi/2\leq\theta_6\leq3\pi/4,\\
&\theta_4-\theta_2\geq\pi/4,\\
&\theta_6-\theta_4\geq\pi/4.
\end{aligned}
\]
Esse sistema não é vazio; por exemplo, (theta2,theta4,theta6)=(0,pi/4,pi/2) satisfaz as restrições angulares. Portanto, a cota direcional isolada não prova a não atingibilidade de A7.

## Próxima obstrução a investigar

Resta impor as posições e comprimentos dos sete segmentos: todos os 14 pares não consecutivos devem cruzar propriamente, os 14 pontos de cruzamento devem ser distintos e não pode haver concorrência tripla. A questão de atingibilidade é, portanto, uma viabilidade geométrica sob direções parcialmente fixadas; não pode ser decidida apenas pelo empacotamento angular.

**Classificação:** lema de rigidez angular necessário, provado; existência ou impossibilidade de realização geométrica, em aberto.
