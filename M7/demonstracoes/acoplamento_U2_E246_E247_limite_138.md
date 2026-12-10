# M=7 — acoplamento de U2 com E246 e E247

## Limite de cadeia

A cadeia C2 contém o termo positivo
\[
(p-s)c-bp+bv+s-v>0,
\]
que, como \(p-s<0\), equivale a
\[
c<U_2=\frac{b(v-p)+s-v}{s-p}.
\]

A raiz do determinante externo \(E_{247}\) é
\[
T_{247}=1+\frac{(v-p)(h-1)}{q-p},
\qquad E_{247}=(q-p)(T_{247}-c).
\]

## Identidade exata

Pela definição,
\[
E_{246}=bp-bq-hp+hs+q-s.
\]
Subtraindo:
\[
\boxed{
U_2-T_{247}
=\frac{(p-v)E_{246}}{(p-q)(p-s)}.
}
\]
Como \(p-v<0\), enquanto \(p-q<0\) e \(p-s<0\), o fator que multiplica \(E_{246}\) é estritamente negativo. Logo
\[
\operatorname{sgn}(U_2-T_{247})=-\operatorname{sgn}(E_{246}).
\]

Se \(E_{246}>0\), então \(U_2<T_{247}\). Com \(c<U_2\), segue \(c<T_{247}\), portanto
\[
\boxed{E_{246}>0\Longrightarrow E_{247}>0.}
\]

Esta implicação é distinta da já obtida \(E_{246}>0\Rightarrow E_{146}>0\): agora ela também força o sinal de \(E_{247}\).

## Contagem combinatória atualizada

Acrescentando a implicação acima às restrições já auditadas no verificador, a enumeração exata dos 1.024 vetores de sinais deixa
\[
\boxed{138}
\]
padrões sobreviventes, contra 166 anteriormente.

**Escopo:** 138 é um limite superior necessário para padrões externos nesta normalização. Não afirma que os 138 padrões sejam realizáveis, nem resolve a viabilidade das desigualdades restantes, a interioridade ou a cobertura das 2.520 ordens globais.

## Verificação

O script associado reconstrói \(U_2-T_{247}\) simbolicamente a partir das fórmulas e verifica a contagem finita após inserir a implicação.
