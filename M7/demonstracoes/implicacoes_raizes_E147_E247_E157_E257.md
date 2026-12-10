# M=7 — duas novas implicações entre sinais externos por ordenação de raízes

## Hipóteses

Na normalização
\[
0<p<1<q<r<s<v,
\]
as cadeias orientadas fornecem, entre outras,
\[
q-hp>0,\qquad r-ap>0.
\]
Todos os determinantes externos considerados são estritamente não nulos.

## Lema A — relação entre E147 e E247

Temos
\[
E_{147}=vh-qc=q(T_{147}-c),
\qquad T_{147}=\frac{vh}{q},
\]
e
\[
E_{247}=(v-p)(h-1)-(q-p)(c-1)
=(q-p)(T_{247}-c),
\]
onde
\[
T_{247}=1+\frac{(v-p)(h-1)}{q-p}.
\]
A diferença simplifica exatamente para
\[
\boxed{
T_{147}-T_{247}
=\frac{(v-q)(q-hp)}{q(q-p)}>0.
}
\]
Logo \(T_{247}<T_{147}\). Se \(E_{247}>0\), então \(c<T_{247}<T_{147}\), e portanto
\[
\boxed{E_{247}>0\Longrightarrow E_{147}>0.}
\]
A combinação \((E_{147}<0,E_{247}>0)\) é impossível.

## Lema B — relação entre E157 e E257

Analogamente,
\[
E_{157}=av-rc=r(T_{157}-c),
\qquad T_{157}=\frac{av}{r},
\]
e
\[
E_{257}=(v-p)(a-1)-(r-p)(c-1)
=(r-p)(T_{257}-c),
\]
com
\[
T_{257}=1+\frac{(v-p)(a-1)}{r-p}.
\]
A identidade exata é
\[
\boxed{
T_{157}-T_{257}
=\frac{(v-r)(r-ap)}{r(r-p)}>0.
}
\]
A positividade decorre de \(v>r\), \(r-ap>0\), \(r>0\) e \(r-p>0\). Assim,
\[
\boxed{E_{257}>0\Longrightarrow E_{157}>0.}
\]
A combinação \((E_{157}<0,E_{257}>0)\) é impossível.

## Contagem combinatória conjunta

A assinatura externa contém dez sinais:
\[
(E_{135},E_{136},E_{137},E_{146},E_{147},
E_{157},E_{246},E_{247},E_{257},E_{357}).
\]
As três restrições já demonstradas sobre subconjuntos disjuntos de sinais são:
1. \(E_{136}>0\Rightarrow E_{135}>0\) e \(E_{146}>0\);
2. \(E_{246}>0\Rightarrow E_{146}>0\);
3. \(E_{247}>0\Rightarrow E_{147}>0\);
4. \(E_{257}>0\Rightarrow E_{157}>0\).

Para os quatro sinais \((E_{135},E_{136},E_{146},E_{246})\), restam 8 dos 16 padrões, conforme a demonstração anterior. Cada um dos pares disjuntos \((E_{147},E_{247})\) e \((E_{157},E_{257})\) admite no máximo 3 dos 4 padrões. Os sinais \(E_{137}\) e \(E_{357}\) permanecem livres nesta contagem.

Portanto, o número de padrões que podem sobreviver a estas implicações necessárias é no máximo
\[
8\cdot3\cdot3\cdot2\cdot2
=\boxed{288}.
\]
Equivalente a 288 dos 1.024 padrões originais. Isso é um teto combinatório necessário, não uma afirmação de que os 288 padrões sejam realizáveis.

## Escopo

As duas identidades de limiares e as implicações de sinais são provadas sob as desigualdades indicadas. A contagem 288 é combinatória e depende de os subconjuntos de sinais envolvidos serem disjuntos, como na lista acima. Ainda faltam as demais comparações de raízes, as condições independentes de \(c\), a viabilidade nos parâmetros \((p,q,r,s,v,h,a,b)\) e a cobertura das 2.520 ordens globais.
