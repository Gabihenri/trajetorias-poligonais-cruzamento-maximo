# Fechamento das comparações de L1 com as seis raízes externas — M=7

## Hipóteses de ordem e condição constante decisiva

\[
0<p<1<q<r<s<v,\qquad h>0.
\]
O limite inferior é
\[
L_1=-\frac{v-1}{1-p}.
\]
A condição constante da cadeia C3:235 é
\[
a(1-p)+r-1>0.
\]
Escrevendo \(d=1-p>0\), ela equivale a
\[
ad>-(r-1).
\]

As raízes externas são
\[
T_{137}=0,\quad T_{147}=\frac{vh}{q},\quad
T_{157}=\frac{av}{r},
\]
\[
T_{247}=1+\frac{(v-p)(h-1)}{q-p},\quad
T_{257}=1+\frac{(v-p)(a-1)}{r-p},\quad
T_{357}=\frac{(v-1)a}{r-1}.
\]

## Comparações automáticas

Já se tem:
\[
L_1-T_{137}=\frac{v-1}{p-1}<0.
\]
Além disso,
\[
L_1-T_{147}
=-\frac{hv(p-1)-q(v-1)}{q(p-1)}<0,
\]
pois o numerador interno e o denominador são negativos.

Também
\[
L_1-T_{247}
=-\frac{(p-v)[h(p-1)-(q-1)]}{(p-1)(p-q)}<0.
\]
Aqui os dois fatores do numerador antes do sinal externo são negativos e o denominador é positivo.

## As três comparações que dependem de C3:235

As diferenças fatoram como
\[
L_1-T_{157}
=-\frac{av(p-1)-r(v-1)}{r(p-1)},
\]
\[
L_1-T_{257}
=-\frac{(p-v)[a(p-1)-(r-1)]}{(p-1)(p-r)},
\]
\[
L_1-T_{357}
=-\frac{(v-1)[a(p-1)-(r-1)]}{(p-1)(r-1)}.
\]

Defina
\[
K=a(p-1)-(r-1)=-ad-(r-1).
\]
Da condição C3:235, \(ad>-(r-1)\), segue imediatamente
\[
K<0.
\]
Como os fatores restantes nas duas últimas diferenças têm sinais conhecidos, concluímos
\[
\boxed{L_1<T_{257}},\qquad
\boxed{L_1<T_{357}}.
\]

Para a primeira, defina
\[
N=av(p-1)-r(v-1)=-avd-r(v-1).
\]
Multiplicando \(ad>-(r-1)\) por \(-v<0\), a desigualdade inverte:
\[
-avd<v(r-1).
\]
Logo
\[
N<v(r-1)-r(v-1)=r-v<0.
\]
Como \(r(p-1)<0\), a expressão fatorada fornece
\[
\boxed{L_1<T_{157}}.
\]

## Conclusão

Todas as seis raízes externas ficam estritamente acima de \(L_1\):
\[
\boxed{L_1<T_{137},T_{147},T_{157},T_{247},T_{257},T_{357}.}
\]

Portanto, o limite inferior \(c>L_1\), isoladamente, não impõe nenhum dos seis sinais externos dependentes de \(c\). Esta família de comparações não elimina assinaturas.

**Classificação:** seis desigualdades rigorosamente demonstradas a partir da ordem e das condições constantes já presentes no sistema. Isso não altera o teto de assinaturas sobreviventes; a redução depende agora de outros limites inferiores, das comparações entre limites e das condições independentes de \(c\).
