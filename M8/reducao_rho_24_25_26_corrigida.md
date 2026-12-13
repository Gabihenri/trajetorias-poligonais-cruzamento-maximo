# M8 — reducao correta por rho=y/(-x) para as incidencias 24, 25 e 26

## 1. Correcao de uma desigualdade anterior

Na nota `combinacao_24_25_26_razao_externa.md), a traducao de (t_{25}<1) foi escrita incorretamente. Como
[
t_{25}=b-(1-a)\rho,qquad \rho=\frac{y}{-x}>0,
]
e (0<b<1), (t_{25}<1) e automatico. A condicao nao e uma cota inferior para rho. A condicao nao trivial e (t_{25}>0), que da a cota superior abaixo.

## 2. Parametrizacao

Ponha (X=-x>0) e (ho=y/X>0). Entao:
[
v_2=(-X,\rho X),quad D_{24}=X(a\rho+b).
]

## 3. Cruzamento (2,4)

As condicoes corrigidas (D_{24}>b) e (0<y<D_{24}) tornam-se:
[
X(a\rho+b)>b,
qquad \rho<a\rho+b.
]
Como (0<a<1), a segunda equivale a
[
\boxed{0<\rho<\frac{b}{1-a}.} 	ag{R}
]
A primeira equivale a
[
\boxed{X>\frac{b}{a\rho+b}.} 	ag{X1}
]

## 4. Cruzamento (2,5)

Os parametros sao
[
s_{25}=1-\frac{1-a}{X},qquad
t_{25}=b-(1-a)\rho.
]
Logo (0<s_{25}<1) equivale a (X>1-a), e (0<t_{25}<1) equivale a
[
0<\rho<\frac{b}{1-a}.
]
A cota superior (t_{25}<1) e automatica porque (b<1) e (ho>0). Portanto:
[
\boxed{X>1-a,qquad 0<\rho<\frac{b}{1-a}.} 	ag{X2}
]
A cota para rho coincide exatamente com (R), nao acrescenta nova restricao.

## 5. Cruzamento (2,6)

Com (D_{26}=yA-xB=X(A\rho+B)) e
[
T_{26}=(1-a)y-(1-b)x
=X((1-a)\rho+1-b),
]
as condicoes (0<t_{26}<1) dao:
[
0<(1-a)\rho+1-b<A\rho+B.
]
A positividade esquerda e automatica. A desigualdade direita equivale a:
[
oxed{(1-a-A)\rho< B+b-1.} 	ag{R26}
]
A condicao (0<s_{26}<1) e (-D_{26}<N_{26}<0), onde
[
N_{26}=(1-b)A-(1-a)B.
]
Como (D_{26}=X(A\rho+B)>0), isso equivale a:
[
oxed{N_{26}<0,qquad
X>\frac{-N_{26}}{A\rho+B}.} 	ag{S26}
]

## 6. Faixa final correta

As tres incidencias reduzem-se a:
[
\boxed{
0<\rho<\frac{b}{1-a},quad
(1-a-A)\rho<B+b-1
}
]
e
[
oxed{
X>\max\left\{1-a,\frac{b}{a\rho+b},
\frac{-N_{26}}{A\rho+B}\right\},
quad N_{26}<0.
}
]
Na regiao quase otima, (a,b,A\to0), (B\to1), e (N_{26}\to-1). A segunda desigualdade de rho tem ambos os lados pequenos e seu efeito depende da taxa relativa de (B+b-1) e (1-a-A). Nao se pode concluir vazio ou nao vazio sem controlar essas taxas.

## 7. Conclusao e proximo passo

A reducao unidimensional foi obtida, mas (24) e (25) dao a mesma cota superior de rho. O conteudo novo e a desigualdade (R26), que acopla rho aos parametros centrais. O proximo passo e substituir (A=ea/f), (B=(1-eb)/f) em (R26) e estudar se a faixa de rho pode ser nao vazia para parametros positivos tendendo ao limite.
