# Ramo S2 colapsado — estrutura exata da configuração-limite (M=8)

## Hipóteses

Trabalhamos no regime de rigidez angular para M=8, com direções-limite
\[
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)\pmod\pi,
\]
e com exatamente um segmento colapsado: \(S_2^*\). Pelo resultado de concentração, o ponto de colapso \(Q\) pertence a todos os segmentos-limite. Pelos vértices forçados:
\[
P_1^*=P_2^*=P_4^*=P_6^*=Q.
\]
Os segmentos \(S_1,S_3,S_4,S_5,S_6,S_7,S_8\) são não degenerados.

## Teorema — três sobreposições limite obrigatórias

Necessariamente:
\[
\boxed{S_3^*=S_4^*=[Q,P_3^*],}
\]
\[
\boxed{S_5^*=S_6^*=[Q,P_5^*],}
\]
e
\[
\boxed{S_7^*\subseteq S_8^*.}
\]

### Demonstração

Como \(P_2^*=P_4^*=Q\), os extremos de \(S_3^*\) são \(Q,P_3^*\), enquanto os de \(S_4^*\) são \(P_3^*,Q\). Portanto são o mesmo segmento fechado. A não degenerescência de ambos garante \(P_3^*\ne Q\).

Do mesmo modo, como \(P_4^*=P_6^*=Q\), os segmentos \(S_5^*\) e \(S_6^*\) são ambos o segmento fechado de extremos \(Q,P_5^*\), e \(P_5^*\ne Q\).

Finalmente, \(S_7^*=[Q,P_7^*]\). Já \(S_8^*\) contém tanto \(P_7^*\), seu extremo compartilhado com \(S_7^*\), quanto \(Q\), pela proposição de concentração. Como um segmento é convexo, contém o segmento que liga quaisquer dois de seus pontos. Logo
\[
[Q,P_7^*]\subseteq S_8^*.
\]
\(\square\)

## Forma coordenada do esqueleto

Após translação para \(Q=(0,0)\), e escolhendo os eixos de acordo com as direções-limite, a configuração tem a forma
\[
\begin{aligned}
P_0^*&=(\alpha,0),&
P_1^*&=(0,0),&
P_2^*&=(0,0),\\
P_3^*&=(\beta,\beta),&
P_4^*&=(0,0),&
P_5^*&=(0,\gamma),\\
P_6^*&=(0,0),&
P_7^*&=(\delta,-\delta),&
P_8^*&=(\eta,-\eta),
\end{aligned}
\]
com
\[
\alpha\ne0,\quad\beta\ne0,\quad\gamma\ne0,\quad\delta\ne0,
\]
e a inclusão \(Q\in[P_7^*,P_8^*]\) equivale a
\[
\delta\eta\le0.
\]
O caso \(\eta=0\) é permitido: nesse caso \(P_8^*=Q\), mas \(S_8^*\) continua não degenerado porque \(P_7^*\ne Q\).

Essa parametrização descreve o esqueleto-limite, não uma trajetória admissível finita.

## Consequência e próximo problema

Qualquer sequência admissível que realize esse ramo precisa aproximar simultaneamente:
- a coincidência limite de \(S_3\) com \(S_4\);
- a coincidência limite de \(S_5\) com \(S_6\);
- a inclusão limite de \(S_7\) em \(S_8\).

Os 21 cruzamentos obrigatórios continuam distintos em cada trajetória finita, mas todos convergem a \(Q\). Portanto, o problema local correto é determinar se as pequenas separações entre os segmentos quase coincidentes podem produzir os sinais de cruzamento exigidos para todos os pares, sem concorrências triplas.

## Classificação lógica

- Coincidência limite \(S_3^*=S_4^*\): **provada**.
- Coincidência limite \(S_5^*=S_6^*\): **provada**.
- Inclusão \(S_7^*\subseteq S_8^*\): **provada**.
- Inexistência de perturbação admissível do esqueleto: **em aberto**.
