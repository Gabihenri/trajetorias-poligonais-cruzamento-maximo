# Restrição da posição do único segmento colapsado — M=8

## Contexto e hipóteses

Considere uma sequência de trajetórias admissíveis de oito segmentos no regime angular rígido
\[
(\theta_1,\ldots,\theta_8)\to
(0,0,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi,
\]
após rotação/reflexão e subsequência, com convergência dos vértices.

Suponha que exatamente um segmento tenha vetor-limite nulo, e denote por \(Q\) o ponto-limite desse segmento. Pelo resultado de concentração anterior, \(Q\) pertence a todos os oito segmentos-limite.

## Lema 1 — três vértices forçados

Temos
\[
\boxed{P_2^*=P_4^*=P_6^*=Q.}
\]

### Demonstração

O vértice \(P_2^*\) pertence simultaneamente a \(S_2^*\) e \(S_3^*\). Como \(Q\) pertence a ambos os segmentos, pertence às respectivas retas-suporte. Essas retas passam por \(Q\) e têm direções-limite distintas (0 e \(\pi/4\)). Logo sua interseção é exatamente \(Q\), e \(P_2^*=Q\).

Analogamente, \(P_4^*\) pertence às retas-suporte de \(S_4^*\) e \(S_5^*\), cujas direções são distintas (\(\pi/4\) e \(\pi/2\)); portanto \(P_4^*=Q\).

Por fim, \(P_6^*\) pertence às retas-suporte de \(S_6^*\) e \(S_7^*\), de direções \(\pi/2\) e \(3\pi/4\), logo \(P_6^*=Q\). \(\square\)

## Teorema 2 — só há duas posições possíveis para um único colapso

Sob as hipóteses acima, se exatamente um dos oito segmentos colapsa, então necessariamente
\[
\boxed{k=2\quad\text{ou}\quad k=7.}
\]

### Demonstração por casos

Como \(P_2^*=P_4^*=P_6^*=Q\):

- Se \(S_1^*\) colapsa, então \(P_0^*=P_1^*\). Como \(Q\in S_1^*\), esse ponto comum é \(Q\). Assim \(P_1^*=P_2^*=Q\), e \(S_2^*\) também colapsa.
- Se \(S_2^*\) colapsa, seus extremos são \(P_1^*=P_2^*=Q\). Isso não força \(S_1^*\) a colapsar.
- Se \(S_3^*\) colapsa, então \(P_2^*=P_3^*=Q\), e como \(P_4^*=Q\), também \(S_4^*\) colapsa. O argumento é simétrico se \(S_4^*\) colapsa.
- Se \(S_5^*\) ou \(S_6^*\) colapsa, a igualdade \(P_4^*=P_6^*=Q\) força também o outro segmento do par a colapsar.
- Se \(S_7^*\) colapsa, então \(P_6^*=P_7^*=Q\), mas \(S_8^*\) ainda pode ser não degenerado.
- Se \(S_8^*\) colapsa, então \(P_7^*=P_8^*\). Como \(Q\in S_8^*\), ambos são \(Q\); junto de \(P_6^*=Q\), isso força também \(S_7^*\) a colapsar.

Portanto, a única degeneração isolada compatível com as condições necessárias é \(S_2^*\) ou \(S_7^*\). \(\square\)

## Observação sobre o alcance

O teorema não elimina os ramos \(S_2\) e \(S_7\). Ele elimina, sob as hipóteses declaradas, as possibilidades de um único colapso nos índices
\[
1,3,4,5,6,8.
\]
A simetria por reversão da trajetória troca os ramos \(S_2\) e \(S_7\). Assim, basta investigar um deles, por exemplo \(S_2\), desde que a transformação de reversão preserve todas as condições usadas.

## Classificação

- Vértices \(P_2^*,P_4^*,P_6^*=Q\): **provado**.
- Redução do único colapso a \(S_2\) ou \(S_7\): **provado**.
- Exclusão dos ramos restantes: **provada sob as hipóteses do regime rígido e da concentração**.
- Exclusão dos dois ramos sobreviventes: **em aberto**.
