# Classificação das ordens de inclinações no regime v<0 — M6, padrão {1,3,5}

**Data:** 11/12/2026  
**Classificação:** partição exata dos casos de ordem; não elimina nenhum caso.

## 1. Restrições já estabelecidas

No regime v<0, escrevemos
[
m_i=x_i/y_i,qquad t=-v>0.
]
As alternâncias de y_i, h_i e q_i implicam
[
m_1>m_0,quad m_1>m_2,quad m_3>m_2,quad m_3>m_0,
]
e
[
m_4>m_iquad(i=0,1,2,3).
]
Além disso,
[
u=y_0y_2(m_2-m_0),quad
w=y_1y_3(m_3-m_1).
]
Como y0y2>0 e y1y3>0:
[
operatorname{sgn}(u)=operatorname{sgn}(m_2-m_0),quad
operatorname{sgn}(w)=operatorname{sgn}(m_3-m_1).
]

As comparações não determinadas são apenas m2 versus m0 e m3 versus m1.

## 2. Quatro ordens estritas

Desconsiderando inicialmente os casos de igualdade, há exatamente quatro ordens lineares compatíveis com as quatro desigualdades obrigatórias:

| Caso | Ordem | Sinal de u | Sinal de w | Sinal de uw |
|---|---|---:|---:|---:|
| A | m0<m2<m1<m3 | + | + | + |
| B | m0<m2<m3<m1 | + | − | − |
| C | m2<m0<m1<m3 | − | + | − |
| D | m2<m0<m3<m1 | − | − | + |

Em todos os casos m4 é maior que os quatro valores listados.

## 3. Compatibilidade com Plücker

A identidade é
[
uw=p_1p_3-p_2t,qquad p_i,t>0.
]
Logo:
- Casos A e D exigem (0<t<p_1p_3/p_2).
- Casos B e C exigem (t>p_1p_3/p_2).

Assim, a identidade de Plücker é compatível com as quatro ordens, desde que t esteja no regime correspondente. Ela não elimina nenhum dos quatro casos apenas por sinais.

## 4. Casos de igualdade

As fronteiras também devem ser consideradas:
- m2=m0 implica u=0 e, por Plücker, t=p1p3/p2, desde que w finito.
- m3=m1 implica w=0 e a mesma igualdade.
- Se ambas as igualdades ocorrem, u=w=0 e Plücker exigiria p1p3=p2t; isso não é por si só impossível.

Essas fronteiras não pertencem às quatro ordens estritas e precisam ser analisadas separadamente em uma sequência assintótica: os sinais podem mudar entre termos sem que a comparação tenha limite estrito.

## 5. Resultado e próxima etapa

A classificação reduz o regime v<0 a quatro câmaras de ordenação e uma fronteira de igualdade. A identidade de Plücker determina qual faixa de t corresponde a cada câmara, mas não fornece contradição.

Próximo passo: inserir as ordens A–D nas seis desigualdades de cruzamento interno, preservando os módulos y_i, para verificar se algum caso é incompatível antes de usar as condições de cruzamento com S6 e a distinção dos pontos de interseção.

**Conclusão:** partição completa por sinais e ordens, sem exclusão de casos. A6 permanece em aberto.
