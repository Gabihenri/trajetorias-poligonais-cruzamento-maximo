# M=7 — acoplamento adicional entre E135, E157 e E357

## Identidade entre as raízes de E157 e E357

As raízes em \(c\) são
\[
T_{157}=\frac{av}{r},\qquad
T_{357}=\frac{(v-1)a}{r-1}.
\]
A diferença é
\[
\boxed{
T_{357}-T_{157}
=\frac{a(v-r)}{r(r-1)}.
}
\]
Como \(v>r>1\), o sinal dessa diferença é exatamente o sinal de \(a\). Além disso, \(E_{135}=-a\).

### Caso 1: E135<0

Aqui \(a>0\), logo \(T_{157}<T_{357}\). Como
\[
E_{157}=r(T_{157}-c),\qquad
E_{357}=(r-1)(T_{357}-c),
\]
segue que
\[
\boxed{E_{157}>0\Longrightarrow E_{357}>0.}
\]

### Caso 2: E135>0

Aqui \(a<0\), logo \(T_{357}<T_{157}\). Portanto
\[
\boxed{E_{357}>0\Longrightarrow E_{157}>0.}
\]

As igualdades dos determinantes são excluídas pela admissibilidade, então todos os sinais são estritos.

## Contagem conjunta refinada

Consideram-se simultaneamente:
- \(E_{136}>0\Rightarrow E_{135}>0\) e \(E_{146}>0\);
- \(E_{246}>0\Rightarrow E_{146}>0\);
- \(E_{247}>0\Rightarrow E_{147}>0\);
- \(E_{257}>0\Rightarrow E_{157}>0\);
- a implicação condicional entre \(E_{157}\) e \(E_{357}\), conforme o sinal de \(E_{135}\).

No bloco \((E_{135},E_{136},E_{146},E_{246})\), sobrevivem 3 padrões com \(E_{135}<0\) e 5 com \(E_{135}>0\). Para o bloco \((E_{135},E_{157},E_{257},E_{357})\), as restrições acima permitem 4 padrões quando \(E_{135}<0\) e 5 quando \(E_{135}>0\).

A contagem conjunta dos dois blocos, que compartilham \(E_{135}\), é assim
\[
3\cdot4+5\cdot5=37.
\]
O par \((E_{147},E_{247})\) permite no máximo 3 padrões; \(E_{137}\) é livre nesta etapa. Logo:
\[
\boxed{N_{\rm assinaturas}\le37\cdot3\cdot2=222.}
\]

## Escopo lógico

222 é um novo limite superior combinatório para os padrões de sinais externos compatíveis com as implicações necessárias demonstradas nesta normalização. Não afirma que os 222 padrões sejam realizáveis. Permanecem as condições constantes dos dez determinantes, as demais comparações de raízes, a viabilidade dos parâmetros e a cobertura das 2.520 ordens globais.
