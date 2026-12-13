# M8 — reducao exata de (1,4) apos usar o cruzamento (1,3)

## 1. Parametros ja estabelecidos

Mantemos
[
v_1=(p,q),quad v_2=(-X,\rho X),quad
v_3=(1,0),quad v_4=(-a,-b),quad v_5=(0,1),
]
com (X,\rho,a,b>0), e do cruzamento proprio (1,3):
[
q=-\lambda\rho X,\quad \lambda>1.
]
Defina
[
L=pb+\lambda\rho Xa.
]

## 2. Parametros de (1,4)

Substituindo q:
[
D_{14}=qa-pb=-L.
]
Os parametros de intersecao simplificam para
[
oxed{
s_{14}=\frac{N}{L},quad
N=b(p+1-X)+a\rho X(\lambda-1),
}
]
[
oxed{
t_{14}=\frac{T}{L},quad
T=\rho X\bigl(p+\lambda(1-X)\bigr).
}
]
A condicao propria (0<s_{14},t_{14}<1), sem presumir sinal de L, equivale exatamente a
[
NL>0,\quad (L-N)L>0,
]
[
TL>0,\quad (L-T)L>0.
]

As diferencas fatoram:
[
oxed{L-N=b(X-1)+a\rho X,}
]
[
oxed{L-T=pb+\rho X\bigl(\lambda(a+X-1)-p\bigr).}
]
Essas fatoracoes sao uteis porque separam as condicoes de sinal e as condicoes de limite superior dos parametros.

## 3. Cruzamento (1,5) em forma compatível

Defina (K=1-a-X). Ja temos
[
s_{15}=1+\frac Kp,\quad
t_{15}=b-\rho X\left(1+\frac{\lambda K}{p}\right).
]
Ponha
[
H=1+\frac{\lambda K}{p}.
]
Entao (0<t_{15}<1) equivale a
[
b-1<\rho XH<b.
]
Essa forma e valida para qualquer sinal de H e evita dividir por uma quantidade cujo sinal nao foi fixado.

Em particular:
- se (H>0), resulta (0<\rho XH<b);
- se (H<0), resulta (b-1<\rho XH<0);
- se (H=0), (t_{15}=b\in(0,1)).

Portanto, (1,5) fornece cotas superiores para ρ em cada ramo, mas nao uma cota inferior positiva uniforme por si so.

## 4. Consequencia imediata de (1,4)

A primeira diferenca exige
[
b(X-1)+a\rho X
]
ter o mesmo sinal de L, enquanto N tambem deve ter o sinal de L. A segunda diferenca exige que
[
pb+\rho X(\lambda(a+X-1)-p)
]
tenha o mesmo sinal de L, e T tambem.

Nao se pode concluir (X>1) sem determinar o sinal de L. Em particular, o ramo (p<0) pode tornar L negativo, enquanto o termo λρXa e positivo. Os dois sinais de L precisam ser tratados.

## 5. Resultado e limite da etapa

Obtivemos uma forma fatorada e sem ambiguidades de sinal para os quatro requisitos do cruzamento (1,4), e uma forma compacta para (1,5). Ainda nao foi provada incompatibilidade com nenhum dos ramos (p>0) ou (p<0), nem uma cota inferior para ρ.

Proximo passo: combinar os sinais (NL>0), (TL>0) com a dicotomia de p, e verificar separadamente L>0 e L<0. So depois disso e seguro dividir desigualdades ou eliminar variaveis.
