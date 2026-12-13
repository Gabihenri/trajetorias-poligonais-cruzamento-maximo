# Teorema — valor exato de A_23

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Enunciado

Para trajetórias poligonais admissíveis com 23 segmentos,
\[
\boxed{A_{23}=\sin\left(\frac{\pi}{12}\right),}
\]
e o máximo é atingido.

## 1. Cota superior

Os 12 segmentos de índices ímpares,
\[
S_1,S_3,\ldots,S_{23},
\]
são dois a dois não consecutivos. Suas direções são 12 pontos distintos no círculo projetivo, cujo comprimento angular é \(\pi\).

Seja \(\delta\) a menor distância angular projetiva entre todos os pares de segmentos não consecutivos. Em particular, a separação entre quaisquer duas das 12 direções ímpares é pelo menos \(\delta\). Os 12 intervalos cíclicos entre essas direções somam \(\pi\), portanto
\[
\delta\leq\frac{\pi}{12}.
\]
Consequentemente,
\[
A_{23}\leq\sin\left(\frac{\pi}{12}\right).
\]

## 2. Construção explícita

Defina as direções dos 23 suportes por
\[
\theta_i=\frac{(i-1)\pi}{24},\qquad i=1,\ldots,23,
\]
e considere
\[
L_i:\quad -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\]
com offsets racionais exatos
\[
\begin{aligned}
(c_1,\ldots,c_{23})=(&3.00377191,-3.00396315,3.01921268,\\
&-2.99685300,2.98392992,-2.98915215,3.03912000,\\
&-2.97158757,2.97888794,-3.03796264,2.98130177,\\
&-2.99876022,2.93024908,-3.00656375,2.96262267,\\
&-3.02196802,2.98367223,-3.00948900,3.01234892,\\
&-2.96872460,2.99614396,-2.95900610,2.98004416).
\end{aligned}
\]

Use a parametrização
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)
+t(\cos\theta_i,\sin\theta_i).
\]
Defina os vértices internos
\[
P_i=L_i\cap L_{i+1},\qquad i=1,\ldots,22,
\]
e os extremos
\[
P_0=X_1(-30),\qquad P_{23}=X_{23}(30).
\]
A trajetória é \(P_0,P_1,\ldots,P_{23}\).

## 3. Certificação da admissibilidade

O verificador racional intervalar usa apenas a biblioteca padrão do Python e limites racionais para \(\pi\), seno e cosseno.

Foram certificados:
- \(1771/1771=\binom{23}{3}\) determinantes de triplas de suportes excluem zero. Logo não há concorrências triplas. A margem inferior mínima é
  \[
  0.0237308246454563>0.
  \]
- As 840 desigualdades de ordenação dos cruzamentos nos 21 suportes internos são estritas, com margem inferior mínima
  \[
  30.2190198855606>0.
  \]
- As 84 desigualdades de ordenação nos dois suportes extremos, com parâmetros iniciais/finais \(t=-30\) e \(t=30\), são estritas, com margem inferior mínima
  \[
  7.27264032947851>0.
  \]

As desigualdades de ordenação significam que, em cada segmento, todos os cruzamentos com suportes não consecutivos ficam estritamente entre seus dois vértices. Assim, todos os pares de segmentos não consecutivos se cruzam propriamente. Os determinantes não nulos garantem que os pontos de cruzamento são distintos. Como as direções \(\theta_i\) são distintas módulo \(\pi\), não há suportes coincidentes nem sobreposições colineares.

Portanto a trajetória construída é admissível.

## 4. Valor funcional

Para dois índices \(i,j\), a distância angular projetiva entre as direções é
\[
d_{ij}=\frac{\pi}{24}\min(|i-j|,24-|i-j|).
\]
Se os segmentos são não consecutivos, \(|i-j|\geq2\), e como \(1\leq |i-j|\leq22\),
\[
d_{ij}\geq\frac{2\pi}{24}=\frac{\pi}{12}.
\]
A igualdade ocorre, por exemplo, para os pares \((S_1,S_3)\) e \((S_{21},S_{23})\). Logo
\[
a(P)=\sin\left(\frac{\pi}{12}\right).
\]
Com a cota superior da seção 1,
\[
\boxed{A_{23}=\sin\left(\frac{\pi}{12}\right),}
\]
e a construção mostra que o máximo é atingido.

## 5. Verificador e execução

Verificador:
M23/verificadores/verificar_M23_intervalos_racionais.py

GitHub Actions:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064611579

Execução Python 3.13: PASS.

## Conclusão

\[
\boxed{A_{23}=\sin(\pi/12)\quad\text{(máximo atingido).}}
\]
