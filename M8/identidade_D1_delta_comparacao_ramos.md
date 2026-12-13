# M8 — identidade de D1 na variavel delta e comparacao entre ramos

## 1. Dados

No ramo (p>0), escrevemos
[
v_1=(p,-L),\quad v_2=(-X,\rho X),\quad
v_3=(1,0),\quad v_4=(-a,-b),\quad
v_5=(0,1),\quad v_6=(-A,-B),
]
[
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k).
]
Defina
[
\delta=k-\rho>0,quad
E=kA+B-m|k-t|,quad H=E+ak+b-1.
]
Dos testes de S1 e S2:
[
k-H<X\delta<k(p+1)-H-L,
]
[
\operatorname{sgn}D_1=-\varepsilon,quad
\operatorname{sgn}D_2=\varepsilon.
]

## 2. Recalculo geometrico de D1

Como (P_7=v_1+cdots+v_7), os extremos de S1 vistos de P7 sao
[
x_1=-P_7,qquad y_1=v_1-P_7.
]
Logo
[
D_1=[x_1,y_1]=[v_1,v_2+cdots+v_7].
]
Calculando:
[
D_1=p(\rho X-b+1-B-\varepsilon tm)
+L(1-a-A-X+\varepsilon m).
]
Usando
[
E=kA+B+\varepsilon m(t-k),quad
H=E+ak+b-1,quad \rho=k-\delta,
]
obtemos a identidade exata:
[
oxed{
\frac{D_1}{p}
=X\rho+k(A+a-\varepsilon m)-H
+\frac Lp(1-a-A-X+\varepsilon m).
}
]
Nenhum termo pequeno foi descartado.

## 3. Ramo positivo: epsilon=+1

O teste de S5 ja exige (m>A). A condicao de sinal (D_1<0) torna-se
[
oxed{
X\rho+k(A+a-m)-H
+\frac Lp(1-a-A-X+m)<0.
}
]
Equivalentemente,
[
k(m-A-a)+H
>
X\rho+\frac Lp(1-a-A-X+m).
]
Como (X\rho>0), uma margem suficientemente grande em (m-A-a) e necessaria, a menos que o ultimo termo seja negativo e compense. A expressao (1-a-A-X+m) nao tem sinal fixado pelas condicoes atualmente provadas. Portanto nao se pode remover esse termo nem concluir impossibilidade.

## 4. Ramo negativo: epsilon=-1

O teste de D2 ja exige
[
a+A+m>1,qquad
\delta>\frac{H}{a+A+m-1}.
]
A condicao de sinal (D_1>0) torna-se
[
oxed{
X\rho+k(A+a+m)-H
+\frac Lp(1-a-A-X-m)>0.
}
]
Pela cota de D2,
[
H<k(a+A+m-1),
]
e assim
[
k(A+a+m)-H>k.
]
Portanto a parte principal satisfaz
[
X\rho+k(A+a+m)-H>X\rho+k>0.
]
Contudo, o termo
[
\frac Lp(1-a-A-X-m)
]
pode ser negativo. Sem uma cota uniforme para ((L/p)(X+m)), nao e licito concluir que (D_1>0) automaticamente. Se, adicionalmente, essa parcela negativa tiver modulo menor que (X\rho+k), o sinal requerido segue.

## 5. Resultado e lacuna precisa

A identidade separa o problema:
- epsilon=+1 exige que a contribuicao (k(m-A-a)+H) supere (X\rho) e o termo de correcao;
- epsilon=-1 tem parte principal estritamente positiva, maior que (X\rho+k), mas ainda depende do controle de ((L/p)(X+m)).

A relacao (L/p\to0), isoladamente, nao controla ((L/p)X) ou ((L/p)m) se X ou m crescerem. A proxima reducao deve obter cotas para X e m a partir das condicoes de cruzamento restantes, ou trabalhar com uma normalizacao global que preserve todas as incidencias. Nenhum ramo foi eliminado.
