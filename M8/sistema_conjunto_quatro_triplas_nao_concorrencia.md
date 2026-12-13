# M8 — sistema conjunto e quatro determinantes de nao concorrencia

## 1. Parametros dos quatro cruzamentos

Adote:
[
v_1=(p,q),quad q=-\lambda\rho X,quad
v_4=(-a,-b),quad v_7=(m,n),quad v_8=(r,s),
]
[
C_x=1-a-A-X,qquad C_y=1-b-B+\rho X.
]

Para os cruzamentos com S7:
[
D_{17}=pn-qm,quad
L_{17}=(p+C_x)n-(q+C_y)m,
]
[
H_{17}=C_xq-C_yp,quad
D_{47}=bm-an,
]
[
G_{47}=(-a-A)n-(1-b-B)m,quad
K_{47}=Ab+a(1-B).
]
Logo
[
\lambda_{17}=L_{17}/D_{17},\quad
\alpha_{17}=H_{17}/D_{17},\quad
\gamma_{47}=G_{47}/D_{47},\quad
\beta_{47}=K_{47}/D_{47}.
]

Para os cruzamentos com S8:
[
D_{18}=ps-qr,quad
L_{18}=(p+C_x+m)s-(q+C_y+n)r,
]
[
H_{18}=(C_x+m)q-(C_y+n)p,quad
D_{48}=br-as,
]
[
G_{48}=(-a-A+m)s-(1-b-B+n)r,
]
[
K_{48}=a+bA-aB+an-bm.
]
Logo
[
\lambda_{18}=L_{18}/D_{18},\quad
\alpha_{18}=H_{18}/D_{18},\quad
\gamma_{48}=G_{48}/D_{48},\quad
\beta_{48}=K_{48}/D_{48}.
]

Todos os denominadores sao nao nulos, pois os cruzamentos sao transversais.

## 2. As quatro condicoes de nao concorrencia

As quatro triplas entre S1,S4,S7,S8 nao podem ser concorrentes. Como os parametros correspondentes estao nos mesmos segmentos, as condicoes equivalentes sao:

### Tripla (S1,S4,S7)
[
\boxed{H_{17}D_{47}-K_{47}D_{17}\ne0.}
]
Isto equivale a (alpha_{17}\ne\beta_{47}).

### Tripla (S1,S4,S8)
[
\boxed{H_{18}D_{48}-K_{48}D_{18}\ne0.}
]
Isto equivale a (alpha_{18}\ne\beta_{48}).

### Tripla (S1,S7,S8)
[
\boxed{L_{17}D_{18}-L_{18}D_{17}\ne0.}
]
Isto equivale a (lambda_{17}\ne\lambda_{18}).

### Tripla (S4,S7,S8)
[
\boxed{G_{47}D_{48}-G_{48}D_{47}\ne0.}
]
Isto equivale a (gamma_{47}\ne\gamma_{48}).

Cada equivalencia segue de denominadores nao nulos. Nao ha suposicao sobre os sinais dos denominadores.

## 3. Sistema semialgebrico conjunto

O problema dos quatro segmentos finais fica formulado por:

1. As oito desigualdades de interioridade para S7:
[
L_{17}D_{17}>0, (D_{17}-L_{17})D_{17}>0,
]
[
H_{17}D_{17}>0, (D_{17}-H_{17})D_{17}>0,
]
[
G_{47}D_{47}>0, (D_{47}-G_{47})D_{47}>0,
]
[
K_{47}D_{47}>0, (D_{47}-K_{47})D_{47}>0.
]

2. As oito desigualdades analogas para S8, substituindo (L,H,D,G,K) pelos indices 18,48.

3. As quatro desigualdades de nao concorrencia (os polinomios em caixas diferentes de zero).

As condicoes de interioridade sao quadraticas nas coordenadas dos vetores, e as quatro exclusoes sao polinomiais. Portanto o acoplamento completo e um problema semialgebrico, nao apenas dois problemas independentes de viabilidade linear.

## 4. Consequencia metodologica

Para cada escolha dos sinais de (D_{17},D_{47},D_{18},D_{48}), as condicoes de interioridade tornam-se um conjunto de desigualdades estritas com sinais fixados. As quatro condicoes de nao concorrencia devem ser preservadas como exclusoes de hipersuperficies; nao podem ser substituidas por uma escolha arbitraria de sinal sem subdividir os casos.

A proxima etapa rigorosa e:
- normalizar a escala de (v_7,v_8) (as condicoes sao invariantes a escala positiva individual de cada vetor);
- enumerar os 16 padroes de sinais dos quatro denominadores;
- para cada padrao, testar a viabilidade semialgebrica, mantendo as quatro exclusoes;
- usar eliminacao simbolica ou certificados de inviabilidade, nunca apenas amostragem numerica.

## 5. Estado

Esta etapa formaliza exatamente todas as condicoes de interioridade e nao concorrencia das quatro triplas. Nenhum padrao foi eliminado. A formulacao e adequada para uma auditoria simbolica/computacional exata.
