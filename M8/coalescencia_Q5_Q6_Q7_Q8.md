# M=8 — coalescência dos pontos Q5=Q6 e Q7=Q8

**Classificação:** lema condicional de incidência-limite. Não é contradição com admissibilidade finita.

## Hipóteses

Considere uma sequência admissível quase ótima, com vértices convergentes após normalização, e suponha que os segmentos-limite (S_5^ast,S_6^ast,S_7^ast,S_8^ast) sejam todos não degenerados. A rigidez angular fornece:
[
	heta_5^astequiv	heta_6^astequivpi/2pmodpi,qquad
	heta_7^astequiv	heta_8^astequiv3pi/4pmodpi.
]
Seja (L) a reta-limite comum de (S_1,S_2), não paralela a essas direções, e (Q_j=Lcapoperatorname{supp}(S_j^ast)).

## 1. Coincidência das retas-suporte consecutivas

Os segmentos (S_5^ast=[P_4^ast,P_5^ast]) e (S_6^ast=[P_5^ast,P_6^ast]) são não degenerados, têm direções paralelas e compartilham (P_5^ast). Logo suas retas-suporte são a mesma reta. Como ambas são transversais a (L), intersectam (L) no mesmo ponto:
[
oxed{Q_5=Q_6.}
]

Analogamente, (S_7^ast,S_8^ast) são não degenerados, paralelos e compartilham (P_7^ast). Portanto:
[
oxed{Q_7=Q_8.}
]

## 2. Cruzamentos obrigatórios e colapso no limite

Os quatro pares
[
(5,7), (5,8), (6,7), (6,8)
]
são não consecutivos, portanto seus segmentos finitos cruzam propriamente.

No limite, os suportes de (S_5^ast,S_6^ast) coincidem, assim como os suportes de (S_7^ast,S_8^ast). As duas direções-limite são distintas, logo as duas retas-suporte-limite se intersectam em um único ponto (R).

Qualquer subsequência dos quatro pontos de cruzamento tem limite pertencente a ambas as retas-suporte. Consequentemente, todos os quatro pontos de cruzamento convergem para o mesmo ponto (R).

Assim, quatro cruzamentos distintos em cada configuração finita podem colapsar num único ponto no limite:
[
oxed{
S_5^{(n)}cap S_7^{(n)},S_5^{(n)}cap S_8^{(n)},S_6^{(n)}cap S_7^{(n)},S_6^{(n)}cap S_8^{(n)}
longrightarrow R.
}
]

## 3. Relação com a reta L

Como (Q_5=Q_6) e (Q_7=Q_8), a ordem unilateral já demonstrada para (Q_5,Q_6,Q_7,Q_8) reduz-se a uma condição sobre dois pontos (Q_A,Q_B), ambos na mesma semirreta de (L) a partir de (P_2^ast), sob a hipótese de (S_3^ast) não degenerado.

Não se conclui que (Q_A=Q_B). As duas retas-limite transversais podem encontrar-se em (R
otin L).

## 4. Limitações

- A conclusão requer que os quatro segmentos-limite sejam não degenerados.
- Os quatro cruzamentos podem convergir ao mesmo ponto sem violar a distinção de cruzamentos em cada trajetória finita.
- A ausência de concorrência tripla também pode falhar apenas no limite.
- Se algum dos quatro segmentos degenerar, a coincidência de suportes e o argumento do ponto (R) precisam ser reavaliados.

## Conclusão

A estrutura limite contém dois pares de suportes coincidentes, e os quatro cruzamentos entre os pares convergem ao mesmo ponto. Isso evidencia uma degeneração combinatória adicional, mas não é, isoladamente, uma obstrução à existência de sequências quase ótimas.
