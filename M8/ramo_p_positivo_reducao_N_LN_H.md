# M8 — ramo p>0: simplificacao de N, L-N e parametro H

## 1. Hipoteses herdadas

No ramo sobrevivente:
[
p>0,quad X>1-a,quad \lambda>1,quad \rho>0.
]
Do cruzamento (1,3):
[
p>\lambda(X-1).
]
Do cruzamento (1,5), com (K=1-a-X<0):
[
p>X-1+a.
]
Defina
[
h=X-1+a>0.
]
Entao (p>h), e (X-1=h-a).

## 2. A condicao N>0 e automatica

A expressao do cruzamento (1,4) e
[
N=b(p+1-X)+a\rho X(\lambda-1).
]
Como (p+1-X=p-(X-1)>a>0), e todos os outros fatores sao positivos,
[
oxed{N>0}
]
automaticamente. Portanto N>0 nao restringe mais o ramo positivo.

## 3. Condicao L-N

A fatoracao e
[
L-N=b(X-1)+a\rho X.
]
Se (X\ge1), ela e automaticamente positiva.
Se (1-a<X<1), equivale a
[
\rho>\frac{b(1-X)}{aX}.
]
Comparando com a cota superior
[
\rho<\frac{b}{1-a},
]
a compatibilidade exige
[
\frac{1-X}{aX}<\frac1{1-a},
]
que equivale a (X>1-a), ja conhecida. Logo nao surge nova obstrucao.

## 4. Reescrita de t15

Para (1,5):
[
t_{15}=b-\rho XH,qquad
H=1-\frac{\lambda h}{p}.
]
A condicao (0<t_{15}<1) e exatamente
[
oxed{b-1<\rho XH<b.}
]
Como (p>h), o sinal de H nao e determinado: H>0 se (p>\lambda h), H=0 se (p=\lambda h), H<0 se (h<p<\lambda h).

- Se (H>0), a condicao fornece (0<\rho XH<b), portanto uma cota superior.
- Se (H=0), (t_{15}=b\in(0,1)), sem restricao adicional.
- Se (H<0), fornece (b-1<\rho XH<0), isto e,
[
\boxed{\rho<\frac{1-b}{X(-H)}.}
]
Tambem aqui e uma cota superior, nao inferior.

## 5. Conclusao desta etapa

No ramo (p>0):
- (N>0) e automatica;
- (L-N>0) e automatica para (X\ge1), e para (1-a<X<1) sua cota inferior e compativel com a cota superior ja conhecida;
- (t_{15}>0) nao produz cota inferior para ρ em nenhum dos tres sinais de H.

Assim, as condicoes examinadas nao eliminam o ramo positivo. O proximo passo deve explorar (L-T>0) e os parametros de (1,6), ou incidencias com (S_7,S_8), onde pode surgir uma restricao independente.
