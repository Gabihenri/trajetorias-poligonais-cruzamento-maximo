# M=7 — acoplamento de E146 e E147 pelo limite superior U4

## Dados

Na normalização ordenada, a quarta cadeia impõe o limite superior
\[
c<U_4=\frac{b(v-q)+h(s-v)}{s-q}.
\]
O determinante externo é
\[
E_{147}=vh-qc=q(T_{147}-c),
\qquad T_{147}=\frac{vh}{q}.
\]
Também
\[
E_{146}=sh-qb.
\]

## Identidade exata

Subtraindo os limites:
\[
\begin{aligned}
U_4-T_{147}
&=\frac{b(v-q)+h(s-v)}{s-q}-\frac{vh}{q}\\
&=\frac{(q-v)(bq-hs)}{q(q-s)}.
\end{aligned}
\]
Como \(q-v<0\) e \(q-s<0\), o fator
\[
\frac{q-v}{q(q-s)}>0.
\]
Além disso \(bq-hs=-E_{146}\). Portanto
\[
\boxed{\operatorname{sgn}(U_4-T_{147})
=-\operatorname{sgn}(E_{146}).}
\]

Se \(E_{146}>0\), então \(U_4<T_{147}\). Como toda configuração admissível satisfaz \(c<U_4\), temos \(c<T_{147}\), isto é,
\[
\boxed{E_{146}>0\Longrightarrow E_{147}>0.}
\]
Equivalentemente, \(E_{147}<0\Rightarrow E_{146}<0\).

## Nova contagem necessária

Aplicando esta implicação adicional à enumeração dos dez sinais externos, junto das seis implicações já documentadas no verificador do limite 222, o número de padrões que sobrevivem cai de 222 para
\[
\boxed{166}.
\]
A enumeração considera os 1.024 vetores de sinais e elimina qualquer vetor que viole ao menos uma implicação necessária.

**Escopo:** 166 é um teto combinatório necessário para a normalização ordenada estudada. Não significa que os 166 padrões restantes sejam realizáveis, nem demonstra cobertura das 2.520 ordens globais. O lema usa especificamente o limite superior U4 da cadeia e não pode ser transportado para outra ordem de inclinações sem recalcular os limites.

## Classificação

- Identidade algébrica: provada por expansão.
- Sinal do fator de ordem: provado por \(0<q<r<s<v\).
- Implicação de sinais: provada usando \(c<U_4\).
- Contagem 166: enumeração finita exata, reproduzida no script associado.
