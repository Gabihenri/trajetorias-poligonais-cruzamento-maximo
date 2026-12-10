# Comparações entre os limites de \(c\) das cadeias — M=7

## Objetivo e hipótese

Sob \(0<p<1<q<r<s<v\), as cinco cadeias fornecem dois limites inferiores e sete superiores:
\[
L_1=-\frac{v-1}{1-p},\qquad
L_2=\frac{a(v-q)+h(r-v)}{r-q},
\]
\[
\begin{aligned}
U_1&=\frac{bv}{s},&
U_2&=\frac{b(v-p)+s-v}{s-p},&
U_3&=\frac{b(v-1)}{s-1},\\
U_4&=\frac{b(v-q)+h(s-v)}{s-q},&
U_5&=\frac vp,&
U_6&=\frac{h(v-1)}{q-1},\\
U_7&=\frac{a(s-v)+b(v-r)}{s-r}.
\end{aligned}
\]
A compatibilidade exige \(L_i<U_j\) para os 14 pares.

## Diferenças normalizadas

Em cada caso \(U_j-L_i=N_{ij}/D_{ij}\), com \(D_{ij}>0\) pela ordem dos parâmetros. Portanto, a condição é \(N_{ij}>0\).

### Limites inferiores \(L_1\)

\[
\begin{aligned}
N_{11}&=-bpv+bv+sv-s, &D_{11}&=s(1-p),\\
N_{12}&=(p-v)\,[b(p-1)-(s-1)], &D_{12}&=(1-p)(s-p),\\
N_{13}&=-(v-1)\,[b(p-1)-(s-1)], &D_{13}&=(1-p)(s-1),\\
N_{14}&=bpq-bpv-bq+bv-hps+hpv+hs-hv-qv+q+sv-s,
&D_{14}&=(1-p)(s-q),\\
N_{15}&=v-p, &D_{15}&=p(1-p),\\
N_{16}&=-(v-1)\,[h(p-1)-(q-1)], &D_{16}&=(1-p)(q-1),\\
N_{17}&=-aps+apv+as-av+bpr-bpv-br+bv-rv+r+sv-s,
&D_{17}&=(1-p)(s-r).
\end{aligned}
\]

### Limites inferiores \(L_2\)

\[
\begin{aligned}
N_{21}&=aqs-asv-bqv+brv-hrs+hsv, &D_{21}&=s(r-q),\\
N_{22}&=-apq+apv+aqs-asv+bpq-bpr-bqv+brv
+hpr-hpv-hrs+hsv-qs+qv+rs-rv,
&D_{22}&=(s-p)(r-q),\\
N_{23}&=aqs-aq-asv+av-bqv+bq+brv-br-hrs+hr+hsv-hv,
&D_{23}&=(r-q)(s-1),\\
N_{24}&=-(q-v)\,[aq-as-bq+br-hr+hs],
&D_{24}&=(r-q)(s-q),\\
N_{25}&=apq-apv-hpr+hpv-qv+rv, &D_{25}&=p(r-q),\\
N_{26}&=(q-v)\,[aq-a-hr+h], &D_{26}&=(q-1)(r-q),\\
N_{27}&=-(r-v)\,[aq-as-bq+br-hr+hs],
&D_{27}&=(r-q)(s-r).
\end{aligned}
\]

## Classificação nesta etapa

- \(L_1<U_5\) é automaticamente verdadeira:
  \[
  U_5-L_1=\frac{v-p}{p(1-p)}>0.
  \]
- As outras 13 condições não têm sinal determinado apenas por \(0<p<1<q<r<s<v\). Seus numeradores dependem de \(a,b,h\) ou de combinações desses parâmetros. Devem permanecer como condições semialgébricas até serem combinadas com os determinantes externos e as assinaturas.
- Todos os denominadores \(D_{ij}\) acima são estritamente positivos. Assim, nenhuma desigualdade foi invertida inadvertidamente.

## Verificação computacional e estado

O script M7/verificadores/comparar_limites_cadeias.py reconstrói \(U_j-L_i\), normaliza os denominadores e verifica as 14 identidades por simplificação simbólica. Foi executado independentemente com SymPy: **14 identidades verificadas**. Isso verifica a álgebra das frações, não a satisfatibilidade conjunta das desigualdades.

A suíte pytest do projeto ainda não foi executada nesta etapa.

## Próximo passo

Integrar os seis determinantes externos dependentes de \(c\), por assinatura, aos limites das cadeias. Para cada assinatura, verificar a condição estrita \(\max L<\min U\), junto das quatro condições externas independentes de \(c\). Só depois reduzir os parâmetros e classificar as assinaturas.
