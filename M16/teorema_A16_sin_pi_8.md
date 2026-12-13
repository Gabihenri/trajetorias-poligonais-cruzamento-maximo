# M16 — construção racional histórica e correção da alegação de atingibilidade

> **Correção de estado — 13/12/2026.** Pelo teorema geral, \(A_{16}=\sin(\pi/8)\), mas o supremo não é atingido. A construção abaixo usa \(\theta_i=(i-1)\pi/16\); o par não consecutivo \((S_1,S_{16})\) tem distância projetiva \(\pi/16\), não \(\pi/8\). Assim, sua funcional é \(a(P)=\sin(\pi/16)\), se a trajetória for admissível, e não atinge a cota. Os certificados geométricos são preservados como histórico, mas não provam o antigo resultado angular. Consulte [o teorema geral](../TEOREMA_GERAL_VALOR_EXATO_A_M.md).

## Resultado vigente

Para a classe de trajetórias poligonais admissíveis definida no documento mestre,

\[
\boxed{A_{16}=\sin(\pi/8)}
\]

e o supremo não é atingido.

## Cota superior

A cota geral já demonstrada para todo M é

\[
A_M\leq \sin\!\left(\frac{\pi}{\lceil M/2\rceil}\right).
\]

Para M=16, isso fornece A_16 <= sin(pi/8).

## Testemunha

Use 16 retas-suporte

\[
L_i:\ -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/16,
\]

com offsets racionais

\[
(c_1,\ldots,c_{16})=10^{-6}(
-470887,0,-329546,44856,-218107,134587,-110705,242351,
0,351742,103116,446106,185102,512563,207628,540994).
\]

Os vértices internos são P_i=L_i interseção L_(i+1), para i=1,...,15. Nos suportes extremos, escolhem-se os pontos livres com parâmetro longitudinal t=2, usando

\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)+t(\cos\theta_i,\sin\theta_i).
\]

## Certificação reproduzível

O script `M16/verificadores/verificar_M16_exato.py` verifica:

1. os 560 determinantes de triplas de retas, por redução exata em Q[a], com a=2cos(pi/16) e polinômio mínimo m(a)=a^8-8a^6+20a^4-16a^2+2;
2. as 182 desigualdades estritas de ordenação nos 14 suportes interiores, por aritmética intervalar racional;
3. os 28 parâmetros de cruzamentos não adjacentes nos dois suportes extremos, provando que ficam entre o vértice adjacente e o ponto livre de parâmetro 2.

O intervalo racional isolante usado para a é

\[
\left(\frac{1076879333779927}{548988323589639},
\frac{11659947246933804}{5944189559074565}\right).
\]

Execução: `python M16/verificadores/verificar_M16_exato.py`.

Saída esperada:
- PASS: 560/560 triple determinants nonzero in Q(a)
- PASS: 182/182 interior ordering inequalities strictly negative
- PASS: 28/28 endpoint crossing parameters lie between vertex and t=2

## Conclusão

A não nulidade dos determinantes impede concorrência tripla. Como as direções das retas são distintas, também impede que dois cruzamentos correspondentes a pares diferentes coincidam. As desigualdades de ordenação garantem que os cruzamentos entre suportes não consecutivos estão no interior dos segmentos internos. Os testes dos extremos fazem o mesmo nos dois segmentos de ponta. Portanto, a trajetória finita é admissível.

As direções dos 16 segmentos são consecutivas, com passo pi/16. Entre segmentos não consecutivos, a menor diferença angular módulo pi é pi/8. Logo, a testemunha atinge a(P)=sin(pi/8), fechando a cota superior.

**Classificação:** teorema com testemunha explícita e verificador reproduzível. A novidade bibliográfica específica do funcional angular continua sendo uma questão separada e não é afirmada aqui.
