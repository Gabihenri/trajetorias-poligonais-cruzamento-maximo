# M8 — acoplamento exato dos determinantes D1 e D2

## 1. Notacao

Mantemos
[
Q=1-a-A+\varepsilon m,quad \delta=k-\rho>0,quad \ell=L/p>0.
]
As identidades ja verificadas sao
[
\frac{D_2}{X}=H+\delta Q,
]
e
[
\frac{D_1}{p}=X\rho+k(A+a-\varepsilon m)-H+\ell(Q-X).
]
Os sinais exigidos pelos cruzamentos sao
[
\operatorname{sgn}D_2=\varepsilon,qquad
\operatorname{sgn}D_1=-\varepsilon.
]

## 2. Eliminacao de H

Substituindo (H=D_2/X-\delta Q) na segunda identidade:
[
\boxed{
\frac{D_1}{p}
=k(X+A+a-\varepsilon m)
-\frac{D_2}{X}
+(\delta+\ell)(Q-X).
}
]
Esta e uma relacao exata entre os dois determinantes. Ela e util porque explicita a oposicao de sinais sem eliminar termos de escala.

## 3. Consequencias por ramo

### Ramo epsilon=+1

Temos (m>A), portanto
[
Q=1-a-A+m>1-a>0.
]
As condicoes (D_2>0) e (D_1<0) implicam
[
\boxed{
\frac{D_2}{X}>
k(X+A+a-m)+(\delta+\ell)(Q-X).
}
]
Se (X\le Q), o segundo termo do lado direito e nao negativo. Se (X>Q), ele e negativo e pode compensar o primeiro termo. Como nao foi provado (X\le Q), nao ha contradicao geral.

### Ramo epsilon=-1

Agora
[
Q=1-a-A-m.
]
Como (H>0), (D_2<0) e (D_2/X=H+\delta Q), necessariamente
[
oxed{Q<0,quad a+A+m>1,quad
\delta>\frac{H}{a+A+m-1}.}
]
A identidade acoplada e
[
\frac{D_1}{p}
=k(X+A+a+m)-\frac{D_2}{X}
-(\delta+\ell)(X-Q).
]
Como (D_2<0), os dois primeiros termos sao positivos; o ultimo e negativo. A exigencia (D_1>0) equivale a
[
\boxed{
(\delta+\ell)(X-Q)
<
k(X+A+a+m)-\frac{D_2}{X}.
}
]
Isso fornece uma cota superior combinada para (\delta+L/p), enquanto (D_2<0) fornece a cota inferior para delta. Ainda nao ha incompatibilidade demonstrada.

## 4. O que foi efetivamente ganho

- No ramo positivo, (Q>0), e o sinal de D2 e automatico; D1 exige uma desigualdade adicional dependente da ordem entre X e Q.
- No ramo negativo, (Q<0) e delta tem cota inferior estrita; D1 impõe uma cota superior para (\delta+L/p).
- A oposicao de sinais reduz os dois determinantes a um unico teste escalar por ramo.

## 5. Proximo passo correto

A lacuna agora e controlar (X-Q) e a razao (L/p) a partir dos cruzamentos (1,3), (1,4), (1,5), (1,6) e (2,4), (2,5), (2,6). Nao se deve alegar que (L/p\to0) implica (L(X-Q)/p\to0): isso exigiria uma cota para X-Q ainda nao provada.
