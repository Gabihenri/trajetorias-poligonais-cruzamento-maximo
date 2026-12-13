# M8 — combinacao exata dos cruzamentos (1,3) e (1,5)

## 1. Dados

Usamos
[
v_1=(p,q),quad v_2=(-X,\rho X),quad v_3=(1,0),
quad v_4=(-a,-b),quad v_5=(0,1),
]
com (X,\rho,a,b>0). Do cruzamento proprio (1,3), ja foi provado:
[
q=-\lambda\rho X,\quad \lambda>1,
quad 0<X-\frac p\lambda<1.
]
Para (1,5):
[
s_{15}=1+\frac{1-a-X}{p},qquad
t_{15}=b-\rho X\left(1+\lambda\frac{1-a-X}{p}\right).
]
A condicao propria e (0<s_{15},t_{15}<1).

## 2. Restricoes de s15 e t13

Defina (K=1-a-X). De (0<s_{15}<1):
[
-1<\frac Kp<0.
]
Logo p e K tem sinais opostos e (|K|<|p|).

A condicao de (1,3) equivale a
[
\lambda(X-1)<p<\lambda X.
]

## 3. Caso p>0

Necessariamente (K<0), isto e,
[
X>1-a.
]
As restricoes conjuntas tornam-se:
[
oxed{
X-1+a<p<\lambda X,
qquad p>\lambda(X-1).
}
]
Equivalentemente,
[
oxed{
\max{X-1+a,\lambda(X-1)}<p<\lambda X.
}
]
A faixa e nao vazia para (X>1-a), pois cada limite inferior e estritamente menor que (lambda X). Portanto, os cruzamentos (1,3) e (1,5), sozinhos, nao excluem o ramo (p>0).

A condicao (0<t_{15}<1) fica:
[
0<
b-\rho X\left(1-\lambda\frac{X-1+a}{p}\right)
<1.
]
Como (0<b<1), a desigualdade superior e automatica se o termo subtraido for nao negativo; isso ocorre quando (p\ge\lambda(X-1+a)). Se p for menor, o termo entre parenteses e negativo e a desigualdade superior precisa ser mantida explicitamente. Nao se pode descarta-la sem separar esses subcasos.

## 4. Caso p<0

Necessariamente (K>0), portanto
[
0<X<1-a.
]
As restricoes conjuntas equivalem a:
[
oxed{
\lambda(X-1)<p<X-1+a<0.
}
]
A faixa e nao vazia: como (X-1<0) e (lambda>1), temos (lambda(X-1)<X-1<X-1+a).

A condicao vertical fica:
[
t_{15}=b-\rho X\left(1-\lambda\frac{1-a-X}{|p|}\right),
]
com (0<t_{15}<1). Como (0<b<1), a desigualdade superior e automatica quando o termo entre parenteses e nao negativo; caso contrario, deve ser mantida como restricao adicional.

## 5. Conclusao

A combinacao das condicoes horizontais (s_{13},s_{15}\in(0,1)) produz uma dicotomia rigorosa:
- ramo (p>0): (X>1-a) e (p>\max{X-1+a,\lambda(X-1)});
- ramo (p<0): (X<1-a) e (\lambda(X-1)<p<X-1+a).

Nenhum ramo e eliminado pelas condicoes horizontais. As condicoes sobre (t_{15}) ainda podem restringir ρ, mas dependem da razao (p) e precisam ser combinadas com outras incidencias. Em particular, nao foi obtida ainda uma cota inferior uniforme para ρ.

## 6. Proximo passo

Usar (t_{15}\in(0,1)) em cada ramo e comparar com (t_{13}\in(0,1)), depois integrar a condicao (0<s_{14},t_{14}<1). A analise deve preservar os subcasos de sinal do fator (1+\lambda K/p).
