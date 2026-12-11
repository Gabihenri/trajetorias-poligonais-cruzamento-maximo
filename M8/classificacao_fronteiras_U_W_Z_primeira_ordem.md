# M=8 — classificação das fronteiras lineares U=0, W=0 e Z=0

**Classificação:** consequências necessárias das condições de sinal de primeira ordem no esqueleto estudado. Não é uma classificação completa das sequências admissíveis, pois quando todos os coeficientes relevantes se anulam são necessárias ordens superiores.

Definições:
\[
A=a+q,\quad R=r-a,\quad c=c,
\]
\[
U=A-c,\quad W=c-R,\quad Z=A-R.
\]
Identidade:
\[
U+W=Z.
\]

Os pares críticos fornecem, quando os coeficientes correspondentes são não nulos:
\[
(1,5): Ac<0,\quad
(1,6): cR<0,
\]
\[
(4,6): UZ<0,\quad
(5,8): U^2>0\text{ e }ZW<0.
\]
Na última linha, a primeira condição decorre do produto dos dois primeiros coeficientes lineares do par (5,8), que são U e -U; a segunda decorre dos dois últimos, -2Z e -2W.

## 1. Fronteira U=0

Se U=0, então A=c e W=Z. Se Z for não nulo, o par (5,8) tem produto dos dois últimos coeficientes proporcional a
\[
ZW=Z^2>0,
\]
o que contradiz a condição de lados opostos. Portanto Z=0. Segue W=0.

Agora A=c=R. Se A fosse não nulo, a condição Ac<0 se tornaria A²<0, impossível. Logo
\[
\boxed{U=Z=W=0,\quad A=c=R=0.}
\]

## 2. Fronteira W=0

Se W=0, então Z=U. Se U fosse não nulo, a condição do par (4,6), UZ<0, daria U²<0, impossível. Logo U=Z=0, e novamente
\[
\boxed{U=Z=W=0,\quad A=c=R=0.}
\]

## 3. Fronteira Z=0

A identidade dá W=-U. Se U não for zero, a primeira condição do par (5,8) é satisfeita em primeira ordem, pois o produto é -U²<0; porém os dois últimos coeficientes do par (5,8) se anulam simultaneamente. Também o primeiro produto do par (4,6) se anula.

Assim, a fronteira
\[
\boxed{Z=0,\quad W=-U,\quad U\ne0}
\]
não é excluída pela análise linear disponível. Ela exige expansão de ordem superior dos determinantes críticos dos pares (4,6) e (5,8).

Se U=0, então W=0 e recaímos no caso totalmente degenerado A=c=R=0.

## 4. Resultado consolidado

Toda possibilidade que sobreviva às condições lineares dos quatro pares deve estar em um dos seguintes casos:

1. **Ramo Z=0, U=-W não nulo:** requer análise de ordem superior em (4,6) e (5,8).
2. **Ramo totalmente degenerado:** U=W=Z=0 e A=c=R=0; requer análise de ordem superior em vários pares.

Não sobra uma câmara regular de primeira ordem, nem ramos lineares com U=0 ou W=0 isoladamente.

## 5. Limite lógico

A conclusão é necessária, não suficiente. Não demonstra que qualquer um dos dois ramos restantes seja realizável. Também não exclui outros esqueletos-limite ou outras escalas de aproximação.

A próxima análise deve tratar primeiro Z=0, U=-W≠0, pois é o ramo menos degenerado. Só depois deve ser atacado o ramo A=c=R=0.
