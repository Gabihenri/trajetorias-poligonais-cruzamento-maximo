# Correção crítica do sinal do determinante na parametrização radial — M6

**Data:** 11/12/2026  
**Classificação:** correção algébrica fundamental. Invalida a parametrização de inclinações normalizadas dos documentos recentes sobre v<0.

## 1. Determinante correto

Para
[
P_i=(x_i,y_i)=(y_i m_i,y_i),
]
e convenção
[
[P_i,P_j]=x_i y_j-y_i x_j,
]
temos
[
oxed{[P_i,P_j]=y_i y_j(m_i-m_j).}
]
A versão usada nos documentos anteriores, (y_i y_j(m_j-m_i)), tem sinal invertido.

Logo, todas as fórmulas de q1,q2,q3,u,v,w,h0,...,h3 nos documentos recentes de parametrização precisam ser interpretadas como tendo sinal invertido. As ordenações de inclinação inferidas a partir delas também não são válidas.

## 2. Reparametrização correta

Mantendo
[
(y_0,ldots,y_4)=(A,-B,C,-D,E),quad A,B,C,D,E>0,
]
e (P_5=(0,0)), obtemos:
[
egin{aligned}
q_1&=AB(m_1-m_0),&
q_2&=BC(m_2-m_1),&
q_3&=CD(m_3-m_2),\
u&=AC(m_0-m_2),&
v&=AD(m_3-m_0),&
w&=BD(m_1-m_3),\
h_0&=AE(m_0-m_4),&
h_1&=BE(m_4-m_1),\
h_2&=CE(m_2-m_4),&
h_3&=DE(m_4-m_3).
end{aligned}
]

Do sistema de sinais já estabelecido para o padrão {1,3,5}, temos
[
(h_0,h_1,h_2,h_3)=(+,-,+,-),
quad(q_1,q_2,q_3)=(-,+,-).
]
As quatro primeiras condições dão:
[
m_0>m_4,quad m_1>m_4,quad m_2>m_4,quad m_3>m_4.
]
E os sinais de q_i implicam:
[
m_1<m_0,quad m_2<m_1,quad m_3<m_2.
]
Portanto:
[
oxed{m_4<m_3<m_2<m_1<m_0.}
]
Além disso, v=AD(m3−m0)<0 é automaticamente compatível com essa ordem.

## 3. Normalização afim correta

Como (m_0>m_4), a transformação
[
mmapstorac{m-m_4}{m_0-m_4}
]
preserva a ordem e permite normalizar
[
m_4=0,qquad m_0=1.
]
A única câmara estrita restante é:
[
oxed{0<m_3<m_2<m_1<1.}
]
Assim, as quatro câmaras A–D registradas na parametrização anterior não são a classificação correta. Devem ser descartadas.

## 4. Estado lógico e cautelas

Esta correção é uma consequência direta dos determinantes e dos sinais previamente deduzidos. Ela reduz a ordenação de inclinações, mas **não prova** a existência de uma trajetória admissível nem resolve a questão de A6.

As condições de cruzamento devem ser reescritas integralmente com as fórmulas corrigidas antes de qualquer busca numérica ou conclusão de viabilidade. Em particular:
- não reutilizar os testemunhos ou testes associados às câmaras antigas;
- não tratar a antiga normalização m0=0,m4=1 como válida;
- recalcular todos os fatores determinantes originais;
- verificar separadamente os cruzamentos com S6, os parâmetros interiores, a distinção dos pontos e a ausência de concorrência tripla.

**Conclusão:** a classificação anterior das quatro câmaras v<0 está invalidada. A ordenação correta deduzida é (m_4<m_3<m_2<m_1<m_0). A6 permanece em aberto.
