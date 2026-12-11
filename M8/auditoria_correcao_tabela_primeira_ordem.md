# M=8 — auditoria da tabela de primeira ordem e correção da obstrução global

**Classificação:** correção algébrica. A obstrução global anteriormente deduzida não está demonstrada porque a tabela anterior omitiu variáveis livres dos vértices externos.

## 1. Parametrização auditada

Usamos o esqueleto-limite
\[
(P_0^*,\ldots,P_8^*)=
((-1,0),(1,0),(0,0),(2,2),(0,0),(0,0),(0,0),(1,-1),(-1,1)).
\]
Escrevemos \(P_i(\varepsilon)=P_i^*+\varepsilon(x_i,y_i)+O(\varepsilon^2)\), impondo as restrições direcionais:
\[
y_0=y_1=y_2=h,\quad
y_3-x_3=y_2-x_2=q,\quad
y_4-x_4=q,
\]
\[
x_4=x_5=x_6=a,\quad
x_6+y_6=x_7+y_7=x_8+y_8=r.
\]
As variáveis \(x_0,x_1,x_3,x_7,x_8\) não podem ser descartadas sem uma normalização rígida explicitamente justificada.

A translação horizontal permite fixar \(x_0=0\); a translação vertical permite fixar \(h=0\). Essas escolhas não eliminam \(x_1,x_3,x_7,x_8\).

## 2. Correção explícita para os pares críticos

Após fixar \(x_0=h=0\), os quatro coeficientes de primeira ordem para cada par são:

\[
\begin{array}{c|rrrr}
(1,4)&2(q+x_1+x_3)&2(a+q)&a+2q-x_3&-a+2q+2x_1+x_3\\
(1,5)&2(a+q)&2c&-a+c-q&a-c+q\\
(1,6)&2c&2(-a+r)&-a-c+r&a+c-r\\
(1,7)&2(-a+r)&2r-x_1-2x_7&a-r-x_7&-a-r+x_1+x_7
\end{array}
\]
A convenção é a mesma da tabela anterior: os quatro determinantes orientados, na ordem dos dois extremos do primeiro segmento e dos dois extremos do segundo.

Em particular, para o par (1,4), os dois primeiros coeficientes dependem de \(x_1+x_3\) e de \(a+q\), não apenas de \(a-h+q\). Para (1,7), os coeficientes também dependem de \(x_1,x_7\).

## 3. Consequência para a alegada obstrução

A demonstração anterior introduziu
\[
A=a-h+q,\quad B=c-h,\quad D=-a-h+r
\]
e inferiu uma cadeia de sinais a partir dos pares (1,4), (1,5), (1,6), (1,7). Essa inferência usou coeficientes que não correspondem à expansão completa da parametrização acima.

Portanto, a alegação de que esses quatro pares, por si sós, excluem toda câmara regular de primeira ordem **fica retirada**. O documento anterior deve ser lido como uma tentativa não validada, não como teorema.

## 4. Próxima etapa obrigatória

Recalcular os 84 coeficientes de primeira ordem (quatro para cada um dos 21 pares) com todas as variáveis livres. Em seguida:
1. declarar a normalização rígida e provar que ela não remove graus de liberdade geométricos;
2. construir o sistema de produtos de sinais para todos os pares;
3. separar coeficientes nulos, que exigem ordem superior;
4. somente então procurar câmaras inviáveis e certificados algébricos.

Nenhuma conclusão sobre \(A_8\) decorre desta auditoria. O limite superior angular \(A_8\leq\sqrt2/2\) e a não atingibilidade desse valor permanecem resultados independentes.
