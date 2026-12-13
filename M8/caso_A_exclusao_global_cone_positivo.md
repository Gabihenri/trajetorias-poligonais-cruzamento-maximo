# M8 — Caso A: exclusão global por cone positivo entre S1 e S2

## Teorema

Não existe sequência de trajetórias admissíveis para M=8 cujo limite angular rígido seja
[
(0,0,pi/4,pi/4,pi/2,pi/2,3pi/4,3pi/4)pmodpi
]
e na qual S1* e S2* sejam não degenerados e tenham a mesma orientação vetorial.

A conclusão independe de quais segmentos posteriores degeneram no limite.

## Hipóteses

Em cada trajetória finita, os segmentos S1,...,S8 são não degenerados e todo par não consecutivo cruza propriamente.

No Caso A:
[
u_1=P_1-P_0	o u_1^*
e0,qquad
u_2=P_2-P_1	o u_2^*
e0,
]
com u1* e u2* paralelos e de mesmo sentido.

## Lema do cone positivo uniforme

Se u1^(n),u2^(n) convergem para vetores não nulos de mesmo sentido, então para quaisquer coeficientes positivos α_n,β_n:
[
v_n=alpha_nu_1^{(n)}+eta_nu_2^{(n)}
e0
]
tem direção projetiva convergente à direção comum.

Prova: escolha coordenadas em que a direção-limite comum é o eixo x positivo. Para n grande, as componentes x de ambos os vetores são positivas. Escreva suas inclinações como m1_n,m2_n, ambas tendendo a zero. A inclinação da soma positiva é
[
\frac{\alpha_n(u_1)_x m_{1,n}+\beta_n(u_2)_x m_{2,n}}
{\alpha_n(u_1)_x+\beta_n(u_2)_x},
]
uma média convexa de m1_n e m2_n. Seu valor absoluto é limitado por max(|m1_n|,|m2_n|), que tende a zero. Não é necessário limitar α_n/β_n.

## Aplicação a qualquer segmento Sj, j≥4

Fixe j≥4. Como |j−1|≥2 e |j−2|≥2, a admissibilidade garante cruzamentos próprios:
[
X_{1j}=S_1\cap S_j,qquad
X_{2j}=S_2\cap S_j.
]
Existem α_j,β_j∈(0,1) tais que:
[
X_{1j}=P_1-α_ju_1,qquad
X_{2j}=P_1+β_ju_2.
]
Logo:
[
\boxed{X_{2j}-X_{1j}=α_ju_1+β_ju_2.}
]
Os pontos são distintos: se coincidissem, haveria concorrência tripla S1,S2,Sj. Assim, o vetor é não nulo e paralelo ao suporte de Sj.

Pelo lema, a direção projetiva de Sj deve convergir para a direção comum de u1*,u2*. Isso vale para cada j=4,5,6,7,8, mesmo se Sj* for um ponto.

Mas o padrão angular rígido exige, por exemplo:
[
\theta_4^*=\pi/4\pmod\pi,
]
enquanto a direção de u1*,u2* é 0 módulo π. Contradição.

## Conclusão

Todo o Caso A é excluído: não apenas A3a/A3b, mas qualquer sequência quase ótima em que S1*,S2* sejam não degenerados e tenham o mesmo sentido.

A prova não usa incidências-limite de segmentos degenerados, nem taxas de convergência dos pontos de cruzamento. Usa apenas:
1. cruzamentos próprios de Sj com S1 e S2;
2. ausência de concorrência tripla;
3. mesmo sentido-limite de u1 e u2;
4. direções angulares-limite distintas para os segmentos posteriores.

## Limite global

O Caso B, em que S1* e S2* têm sentidos opostos, não é abrangido: combinações positivas de u1 e u2 podem cancelar-se e não precisam apontar para a direção comum. Também permanecem por tratar os casos em que S1* ou S2* degeneram. Portanto este teorema não fecha ainda a exclusão global da igualdade para A8.
