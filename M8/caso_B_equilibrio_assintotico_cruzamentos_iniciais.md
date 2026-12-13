# M8 — Caso B: condição de equilíbrio longitudinal e transversal

## Configuração

Considere uma sequência quase ótima no Caso B:
[
u_1=P_1-P_0=(a_n,\varepsilon_n),\qquad
u_2=P_2-P_1=(-b_n,\eta_n),
]
em coordenadas ortonormais com eixo x na direção-limite de S1,S2. Aqui:
[
a_n\to a>0,quad b_n\to b>0,quad
\varepsilon_n,\eta_n\to0.
]
Para j=4,...,8, a admissibilidade fornece cruzamentos próprios:
[
X_{1j}=P_1-\alpha_{j,n}u_1,qquad
X_{2j}=P_1+\beta_{j,n}u_2,
]
com α,β∈(0,1).

A diferença:
[
X_{2j}-X_{1j}=(L_{j,n},T_{j,n})
]
tem componentes:
[
L_{j,n}=\alpha_{j,n}a_n-\beta_{j,n}b_n,
]
[
T_{j,n}=\alpha_{j,n}\varepsilon_n+
\beta_{j,n}\eta_n.
]
Os dois pontos são distintos, pois uma coincidência produziria concorrência tripla S1,S2,Sj.

## Condição angular exata no limite

O vetor X2j−X1j é paralelo ao suporte de Sj. Se a direção-limite θj não for horizontal, então Tj,n não pode ser zero para n suficientemente grande, e:
[
\frac{L_{j,n}}{T_{j,n}}\longrightarrow\cot\theta_j
]
após escolher a orientação angular correspondente; como a direção é projetiva, o quociente é independente de inverter o vetor.

Para o padrão angular de M=8:
- j=4,5: θj=π/4, então L/T→1;
- j=6: θj=π/2, então L/T→0;
- j=7,8: θj=3π/4, então L/T→−1.

Portanto, para cada j:
[
\boxed{
\alpha_{j,n}a_n-\beta_{j,n}b_n
=
(c_j+o(1))
(\alpha_{j,n}\varepsilon_n+
\beta_{j,n}\eta_n),
}
]
onde c4=c5=1, c6=0 e c7=c8=−1.

## O que não se pode concluir

Não é válido inferir βj/αj→a/b sem uma hipótese que impeça αj,βj de tenderem simultaneamente a zero. A condição incondicional é o equilíbrio da combinação longitudinal, refinado pela relação com a componente transversal acima.

## Consequência

O Caso B exige cinco balanços assintóticos simultâneos, com três inclinações distintas (1,0,−1). As condições são necessárias, mas ainda não contraditórias: os parâmetros αj,βj podem depender de j e aproximar-se de zero em escalas diferentes.

A próxima etapa é combinar esses balanços com a ordem dos pontos X1j sobre S1 e X2j sobre S2 e com a distinção dos cruzamentos, para tentar obter incompatibilidade.

## Classificação

Condições assintóticas necessárias derivadas diretamente das incidências obrigatórias. Não excluem o Caso B e não demonstram A8<√2/2.
