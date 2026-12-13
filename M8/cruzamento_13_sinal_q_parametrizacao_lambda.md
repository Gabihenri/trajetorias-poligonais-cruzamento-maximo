# M8 — cruzamento (1,3): sinal de q e parametrizacao por lambda

## 1. Incidencia exata

Mantemos
[
v_1=(p,q),\quad v_2=(-X,\rho X),\quad v_3=(1,0),
]
com (X>0), ρ>0. Para o par não consecutivo (1,3),
[
R_{13}=v_1+v_2=(p-X,q+\rho X).
]
Os parâmetros de interseção são
[
s_{13}=\frac{[R_{13},v_3]}{[v_1,v_3]}
=\frac{-(q+\rho X)}{-q}
=1+\frac{\rho X}{q},
]
[
t_{13}=\frac{[R_{13},v_1]}{[v_1,v_3]}
=\frac{-X(q+\rho p)}{-q}
=X\left(1+\frac{\rho p}{q}\right).
]
A incidência própria requer (0<s_{13}<1) e (0<t_{13}<1).

## 2. Sinal obrigatório

Como ρX>0, a condição (s_{13}<1) força
[
oxed{q<0.}
]
A condição (s_{13}>0) dá
[
oxed{-\rho X<q<0.}
]
Portanto o componente vertical de (v_1) tem sinal oposto ao componente vertical positivo de (v_2), e sua magnitude é menor que ρX.

## 3. Parametrização sem perda

Defina
[
q=-\lambda\rho X.
]
Então
[
oxed{\lambda>1},qquad
s_{13}=1-\frac1\lambda.
]
A outra condição fica
[
oxed{0<X-\frac p\lambda<1.}
]
Esta é uma restrição exata e não depende de aproximações assintóticas.

## 4. Consequência para a escala de q

Como ρ→0 e X não tem, até aqui, limite inferior positivo, não se pode concluir automaticamente que q→0. A relação correta é
[
|q|=\lambda\rho X,\quad \lambda>1.
]
Se X permanecer limitado, q→0; se X divergir, a conclusão exige controle adicional. A normalização global μax_i||v_i||=1 limita os vetores, mas X é uma coordenada relativa na base (v3,v5), cuja condição pode degenerar se o ângulo entre essa base e a escala de referência variar. Portanto não usar X=O(1) sem justificar a condição da base.

## 5. Integração com as incidências de S1

A descoberta (q<0) deve ser inserida nas fórmulas já obtidas:
[
D_{14}=qa-pb,qquad D_{16}=qA-pB.
]
Como (a,b,A,B>0), se (pge0), então (D_{14}<0) e (D_{16}<0). Se (p<0), os sinais ficam indeterminados e precisam ser tratados separadamente. Não há justificativa atual para descartar (p<0).

## 6. Conclusão e próximo teste

A incidência (1,3) fixa o sinal de q e reduz a parametrização de (v_1) a (p) e λ, com λ>1 e (0<X-p/λ<1). Isso é progresso estrutural, mas ainda não produz uma cota inferior para ρ.

O próximo teste é combinar a desigualdade (0<X-p/λ<1) com (0<s_{15},t_{15}<1), separando rigorosamente os casos (p>0) e (p<0).
