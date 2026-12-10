# Auditoria de L1 < U4 e L1 < U7 — M=7

## 1. A comparação L1 < U7 é automática

O numerador de (U_7-L_1), com denominador positivo, é
[
N_{17}=-aps+apv+as-av+bpr-bpv-br+bv-rv+r+sv-s.
]
Defina as condições já impostas pelas cadeias:
[
C_{156}=br-as>0,qquad C_{235}=a(1-p)+r-1>0.
]
Vale a identidade exata
[
\boxed{
N_{17}
=\frac{(1-p)(v-r)}{r}C_{156}
+\frac{v(s-r)}{r}C_{235}
+\frac{(s-r)(v-r)}{r}.
}
]
Todos os coeficientes são estritamente positivos pela ordem (0<p<1<r<s<v), e o último termo também é positivo. Logo (N_{17}>0), portanto
[
\boxed{L_1<U_7}.
]

## 2. L1 < U4 não decorre apenas das 20 condições constantes

Para (U_4-L_1), o numerador normalizado é
[
N_{14}=bpq-bpv-bq+bv-hps+hpv+hs-hv-qv+q+sv-s.
]
Considere os valores racionais
[
(p,q,r,s,v)=\left(\frac12,2,3,4,5\right),
]
[
(a,b,h)=\left(-\frac{399998}{100000},
-\frac{5333303}{1000000},
\frac{399998}{100000}\right).
]
A avaliação exata das 20 expressões constantes independentes de (c) (as 16 condições das cadeias e os quatro determinantes externos independentes de (c)) é estritamente positiva. O menor valor é (1/100000). Entretanto,
[
N_{14}=-\frac{3999889}{2000000}<0.
]
Assim, (L_1<U_4) não é consequência lógica apenas dessas 20 condições.

**Limitação importante:** esse ponto é um contraexemplo à implicação algébrica baseada somente nas 20 condições constantes. Não foi certificado como trajetória geometricamente admissível: ainda seria necessário verificar todas as condições de interioridade e os determinantes restantes, inclusive a compatibilidade do intervalo de (c).

## Estado da linha L1

As sete comparações com os limites superiores ficam:
- (L_1<U_1,U_2,U_3,U_5,U_6,U_7): demonstradas;
- (L_1<U_4): não decorre das 20 condições constantes isoladamente; depende de outras condições do sistema ou pode ser uma restrição efetiva.

A próxima etapa é integrar as condições de sinal dependentes de (c) e testar se elas eliminam o contraexemplo ou se há uma testemunha plenamente admissível com (L_1\ge U_4).
