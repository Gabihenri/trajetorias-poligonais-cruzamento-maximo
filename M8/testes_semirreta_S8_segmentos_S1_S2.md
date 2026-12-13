# M8 — testes conjuntos de S8 contra S1 e S2

## Parametrizacao

Usamos
[
v_1=(p,-L),\quad v_2=(-X,\rho X),\quad
v_3=(1,0),\quad v_4=(-a,-b),\quad
v_5=(0,1),\quad v_6=(-A,-B),
]
[
v_7=\varepsilon m(1,-t),\quad
v_8=-\varepsilon r(1,-k),
]
com todos os parametros escalares positivos, (\varepsilon=\pm1), e nos ramos sobreviventes (\varepsilon(k-t)=|k-t|).

Defina
[
E=kA+B-m|k-t|,qquad H=E+ak+b-1.
]
Dos testes anteriores de S3, S4, S5 e S6:
[
0<E<1,qquad 0<H<k.
]

Para testar a semirreta de S8 a partir de P7, escrevemos (w=-\varepsilon(1,-k)). Para cada segmento Si, com extremos relativos (x_i=P_{i-1}-P_7), (y_i=P_i-P_7), o cruzamento proprio pela semirreta equivale a (D_i=[x_i,y_i]), (U_i=[x_i,w]), (V_i=[w,y_i]) terem o mesmo sinal.

## 1. Segmento S2

Os determinantes calculados diretamente sao:
[
D_2=X[A\rho+B+a\rho+b-\varepsilon m\rho+\varepsilon mt-\rho-1],
]
[
U_2=\varepsilon[H-k+X(k-\rho)],
]
[
V_2=-\varepsilon(H-k).
]
Como (H<k), (V_2) tem sinal (\varepsilon). Logo o cruzamento proprio de S2 exige e, para o teste de semirreta, equivale a:
[
\boxed{X(k-\rho)>k-H},qquad
oxed{\varepsilon D_2>0}.
]

## 2. Segmento S1

Os determinantes sao:
[
D_1=-AL+Akp-Ep-LX-La+L\varepsilon m+L+Xp\rho-bp-\varepsilon kmp+p,
]
[
U_1=\varepsilon[H+L+X(k-\rho)-k(p+1)],
]
[
V_1=-\varepsilon[H+X(k-\rho)-k].
]
Pela condicao de S2,
[
H+X(k-\rho)-k>0,
]
portanto (V_1) tem sinal (-\varepsilon). O cruzamento proprio de S1 exige:
[
\boxed{X(k-\rho)<k(p+1)-H-L},
qquad
oxed{-\varepsilon D_1>0}.
]

## 3. Intervalo conjunto e consequencia

Os testes de S1 e S2 juntos impõem:
[
\boxed{
k-H<X(k-\rho)<k(p+1)-H-L.
}
]
A existencia desse intervalo exige:
[
k-H<k(p+1)-H-L
\iff
\boxed{kp>L}.
]
Esta condicao e compativel com o regime angular (L/p\to0), (k\to1), e portanto nao elimina os ramos.

As orientacoes dos determinantes dos segmentos alternam:
[
\boxed{\operatorname{sgn}D_2=\varepsilon,qquad
\operatorname{sgn}D_1=-\varepsilon.}
]
Isso e uma condicao necessaria adicional e deve ser combinada com as expressoes explicitas de D1,D2, nao apenas com o intervalo de X(k-rho).

## 4. Alcance e cautelas

As desigualdades acima testam se a semirreta de direcao w a partir de P7 atravessa os interiores de S1 e S2. Para que o segmento finito S8 faca os dois cruzamentos, seu comprimento r precisa exceder ambos os parametros radiais de interseccao. Nao se deve concluir viabilidade global apenas a partir dos sinais.

Ainda faltam:
- combinar os sinais exigidos de D1 e D2 com as condicoes centrais;
- impor simultaneamente os limites inferiores de r para S1, S2, S3, S4, S5 e S6;
- excluir concorrencias triplas.

Nenhum dos dois ramos (\varepsilon=\pm1) foi eliminado nesta etapa.
