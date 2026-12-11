# M=8 — obstrução global no regime não degenerado de primeira ordem

**Classificação:** teorema algébrico condicional, derivado da tabela de coeficientes de primeira ordem. Exclui o regime em que os coeficientes relevantes são todos não nulos e a primeira ordem decide os quatro requisitos usados. Não exclui regimes com cancelamentos e escalas superiores.

## 1. Dados

Na parametrização da tabela `tabela_determinantes_primeira_ordem_21_pares.md`, defina
\[
A=a-h+q,\qquad B=c-h,\qquad D=-a-h+r.
\]
Os coeficientes relevantes são:
- par (1,4): os dois primeiros coeficientes são \(4\) e \(2A\);
- par (1,5): os dois primeiros coeficientes são \(2A\) e \(2B\);
- par (1,6): os dois primeiros coeficientes são \(2B\) e \(2D\);
- par (1,7): os dois primeiros coeficientes são \(2D\) e \(-2\).

Para cruzamento próprio, o produto dos dois primeiros determinantes deve ser negativo.

## 2. Contradição

Suponha que os quatro produtos sejam decididos pela primeira ordem, isto é, que \(A,B,D\ne0\). As condições dos pares (1,4) e (1,5) dão
\[
4(2A)<0\implies A<0,
\qquad
(2A)(2B)<0\implies AB<0.
\]
Logo \(B>0\).

O par (1,6) exige
\[
(2B)(2D)<0,
\]
portanto \(D<0\).

Por outro lado, o par (1,7) exige
\[
(2D)(-2)<0,
\]
portanto \(D>0\).

Contradição. Assim, não existe perturbação que satisfaça simultaneamente esses quatro cruzamentos quando os coeficientes relevantes são todos não nulos e a primeira ordem é dominante.

## 3. Escopo exato

A prova usa apenas quatro pares e é independente das demais condições. Ela exclui a câmara aberta de primeira ordem descrita acima.

Não exclui:
- \(A=0\), \(B=0\) ou \(D=0\), quando pelo menos um determinante precisa ser expandido até ordem superior;
- escalas assintóticas diferentes;
- configurações-limite não equivalentes ao esqueleto representativo usado na tabela.

Logo, não prova \(A_8<\sqrt2/2\), nem exclui toda sequência quase ótima. O próximo passo é tratar separadamente os estratos algébricos \(A=0\), \(B=0\) e \(D=0\), calculando os primeiros termos não nulos dos determinantes correspondentes.

## 4. Dependência

Derivado da tabela de primeira ordem em `tabela_determinantes_primeira_ordem_21_pares.md`. A conclusão deve ser lida em conjunto com as hipóteses e limitações daquela tabela.
