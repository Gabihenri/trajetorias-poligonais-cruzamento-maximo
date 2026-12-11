# M=8 — expansão de ordem superior na fronteira Z=0, U=-W≠0

**Classificação:** cálculo simbólico de termos dominantes para dois pares críticos, no esqueleto-limite e na parametrização já fixados. Não é certificado de existência nem de impossibilidade.

## 1. Ramo considerado

Mantemos
\[
A=a+q,\quad R=r-a,\quad U=A-c,\quad W=c-R,\quad Z=A-R.
\]
Na fronteira em estudo:
\[
Z=0,\quad R=A,\quad W=-U,\quad U\ne0.
\]
Logo \(r=2a+q\).

Escrevemos
\[
P_i(\varepsilon)=P_i^*+\varepsilon U_i+\varepsilon^2V_i+O(\varepsilon^3),
\]
onde \(V_i=(v_{ix},v_{iy})\). Os coeficientes \(V_i\) ainda não estão sujeitos a restrições adicionais de segunda ordem; portanto, as condições abaixo são necessárias dentro desta expansão, mas não fecham o sistema.

## 2. Par (4,6)

Na ordem dos quatro determinantes definidos na tabela corrigida:
- primeiro determinante: coeficiente de \(\varepsilon\) igual a \(2U\);
- segundo determinante: o termo de ordem 1 zera na fronteira; o coeficiente de \(\varepsilon^2\) é
\[
-2(v_{4x}-v_{4y}-v_{6x}+v_{6y});
\]
- terceiro determinante: coeficiente de \(\varepsilon\) igual a \(2W=-2U\);
- quarto determinante: os termos de ordens 1 e 2 são nulos; o coeficiente de \(\varepsilon^3\) é
\[
-U(v_{4x}-v_{6x}).
\]

Assim, para \(\varepsilon>0\) pequeno, os dois testes de lados opostos deste par exigem:
\[
U(v_{4x}-v_{4y}-v_{6x}+v_{6y})>0,
\]
e
\[
v_{4x}-v_{6x}<0.
\]

A quarta entrada não é decidida na segunda ordem: seu primeiro termo potencialmente não nulo é cúbico.

## 3. Par (5,8)

- primeiro e segundo determinantes têm coeficientes lineares \(U\) e \(-U\), cujo produto é estritamente negativo;
- terceiro determinante tem coeficiente linear zero e coeficiente quadrático
\[
-2(v_{4x}+v_{4y}-v_{7x}-v_{7y}-v_{8x}-v_{8y});
\]
- quarto determinante tem coeficiente linear \(-2W=2U\).

A condição de lados opostos para o segundo par de extremos exige:
\[
U(v_{7x}+v_{7y}+v_{8x}+v_{8y}-v_{4x}-v_{4y})>0.
\]

## 4. Interpretação

As condições obtidas são:
\[
\boxed{
\begin{aligned}
&U(v_{4x}-v_{4y}-v_{6x}+v_{6y})>0,\\
&v_{4x}-v_{6x}<0,\\
&U(v_{7x}+v_{7y}+v_{8x}+v_{8y}-v_{4x}-v_{4y})>0.
\end{aligned}}
\]
Elas não formam contradição imediata: envolvem combinações distintas das variáveis de segunda ordem. Portanto, o ramo \(Z=0,U\ne0\) sobrevive a este teste parcial.

## 5. Próxima verificação

É necessário:
1. impor as condições de segunda ordem que decorrem da manutenção das direções-limite e da parametrização geométrica completa;
2. expandir todos os determinantes que se anulam até a ordem dominante;
3. combinar os pares adicionais, especialmente (2,5), (2,6), (3,5), (3,6), (4,6), (5,8) e (6,8);
4. verificar se as desigualdades resultantes admitem solução real.

Não inferir existência apenas porque este subconjunto de desigualdades não contradiz.
