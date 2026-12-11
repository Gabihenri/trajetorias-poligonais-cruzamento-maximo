# Regime v<0 e ordenação de inclinações — padrão {1,3,5}, M6

**Data:** 11/12/2026  
**Classificação:** equivalências geométricas exatas e partição algébrica; não há contradição concluída.

## 1. Inclinações radiais

Como S6 é horizontal e os cruzamentos próprios de S1,...,S4 com S6 são interiores, os valores y0,...,y4 são não nulos e têm sinais
[
y_0>0,quad y_1<0,quad y_2>0,quad y_3<0,quad y_4>0.
]
Defina m_i=x_i/y_i para i=0,...,4. Para quaisquer i,j:
[
[P_i,P_j]=y_i y_j(m_j-m_i).
]

Também
[
h_i=[P_i,P_4]=y_i y_4(m_4-m_i).
]
Como h0>0,h1<0,h2>0,h3<0 e y_i y_4 alterna com os mesmos sinais, conclui-se
[
oxed{m_i<m_4quad(i=0,1,2,3).}
]
**Correção de orientação:** a expressão é (h_i=y_i y_4(m_4-m_i)), não (y_i y_4(m_i-m_4)). Portanto, todos os quatro m_i são menores que m4.

Dos sinais q1<0,q2>0,q3<0:
[
q_1=y_0y_1(m_1-m_0)<0implies m_1>m_0,
]
[
q_2=y_1y_2(m_2-m_1)>0implies m_2<m_1,
]
[
q_3=y_2y_3(m_3-m_2)<0implies m_3>m_2.
]
Assim:
[
oxed{m_4>{m_0,m_1,m_2,m_3},quad m_1>m_0,quad m_1>m_2,quad m_3>m_2.}
]

## 2. Interpretação exata de v<0

Como
[
v=[P_0,P_3]=y_0y_3(m_3-m_0)
]
e y0y3<0:
[
oxed{v<0iff m_3>m_0.}
]
Logo, nesse regime a ordenação inclui
[
m_4>m_1>m_0,quad m_4>m_3>m_2,
]
mas não determina a ordem entre m1 e m3, nem entre m0 e m2.

## 3. Partição da identidade de Plücker

Escreva t=−v>0. Então
[
uw=p_1p_3-p_2t.
]
A partição exata é:
- Se (0<t<p_1p_3/p_2), então uw>0: u e w têm o mesmo sinal.
- Se (t=p_1p_3/p_2), então uw=0: u=0 ou w=0.
- Se (t>p_1p_3/p_2), então uw<0: u e w têm sinais opostos.

As cotas necessárias previamente obtidas permanecem
[
u>p_2-p_1,quad u>p_3-t,quad
w>p_2-p_3,quad w>p_1-t.
]
Essas cotas não fixam, em todos os casos, o sinal de u ou w.

## 4. O que a ordenação ainda não resolve

As desigualdades de inclinação estabelecem que m1>m0 e m3>m2, e que m3>m0 no regime v<0. Não determinam se m3 é maior ou menor que m1. Como
[
w=y_1y_3(m_3-m_1),quad y_1y_3>0,
]
o sinal de w é exatamente o sinal de m3−m1. Analogamente,
[
u=y_0y_2(m_2-m_0),quad y_0y_2>0,
]
e o sinal de u é o sinal de m2−m0.

Portanto, a próxima redução geométrica deve separar as duas ordens possíveis entre m3,m1 e entre m2,m0 e cruzá-las com a partição de uw. Não se pode inferir esses sinais apenas de v<0.

**Conclusão:** a condição v<0 foi convertida na ordem m3>m0; a identidade de Plücker foi dividida em três regimes de sinal do produto uw. Nenhuma contradição nem construção admissível foi obtida. A6 permanece em aberto.
