# Prova de L2 < U2 — M=7

Considere
[
L_2=\frac{a(v-q)+h(r-v)}{r-q},\qquad
U_2=\frac{b(v-p)+s-v}{s-p},
]
com (0<p<1<q<r<s<v). Os denominadores são positivos.

O numerador de (U_2-L_2), após multiplicação por ((s-p)(r-q)>0), é
[
egin{aligned}
N_{22}={}&-apq+apv+aqs-asv+bpq-bpr-bqv+brv\
&+hpr-hpv-hrs+hsv-qs+qv+rs-rv.
end{aligned}
]
Agrupando,
[
N_{22}=a(s-p)(v-q)+b(r-p)(v-q)
+h(s-p)(v-r)-(r-q)(v-s).
]

Defina as expressões positivas já impostas pelas cadeias:
[
C_{245}=h(r-p)-a(q-p)-(r-q)>0,
]
[
C_{256}=b(r-p)-a(s-p)+(s-r)>0.
]
Vale a identidade algébrica exata
[
\boxed{
N_{22}=\frac{(s-p)(v-r)}{r-p}C_{245}
+\frac{(v-p)(r-q)}{r-p}C_{256}.
}
]
Como (s-p>0), (v-r>0), (v-p>0), (r-q>0) e (r-p>0), ambos os coeficientes são estritamente positivos. Logo (N_{22}>0), e portanto
[
\boxed{L_2<U_2}.
]

## Fechamento das comparações de L2

Com esta demonstração, todas as sete comparações estão provadas:
[
L_2<U_j,\qquad j=1,2,3,4,5,6,7.
]
Isso fecha a auditoria das sete cotas superiores em relação ao limite inferior (L_2). Não significa, por si só, que todas as outras comparações (L_i<U_j) estejam resolvidas nem que a viabilidade global dos sistemas esteja decidida.
