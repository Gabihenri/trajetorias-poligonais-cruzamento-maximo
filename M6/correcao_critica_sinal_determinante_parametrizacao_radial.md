> **RETIFICADO — consultar a versão corrigida.** O sinal do determinante ([P_i,P_j]=y_i y_j(m_i-m_j)) está correto, mas a dedução dos sinais de (q_i) neste documento está invertida. A relação correta é (operatorname{sgn}(q_i)=operatorname{sgn}(h_{i-1})), resultando, no regime (v<0), em (m_4<m_2<m_3<m_0<m_1). Ver `M6/certificado_racional_admissibilidade_dez_cruzamentos.md`.

# Correção crítica do sinal do determinante na parametrização radial — M6

**Data:** 11/12/2026  
**Classificação:** correção algébrica fundamental. Invalida a parametrização de inclinações normalizadas dos documentos recentes sobre v<0.

## 1. Determinante correto

Para
[
P_i=(x_i,y_i)=(y_i m_i,y_i),
]
e convenção ([P_i,P_j]=x_i y_j-y_i x_j), temos
[
oxed{[P_i,P_j]=y_i y_j(m_i-m_j).}
]
A fórmula usada anteriormente, (y_i y_j(m_j-m_i)), tem sinal invertido.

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

Do sistema de sinais já estabelecido:
[
(h_0,h_1,h_2,h_3)=(+,-,+,-),
quad(q_1,q_2,q_3)=(-,+,-).
]
Concluímos:
[
m_0>m_4,quad m_1>m_4,quad m_2>m_4,quad m_3>m_4,
]
[
m_1<m_0,quad m_2>m_1,quad m_3<m_2.
]
No regime v<0, como (v=AD(m_3-m_0)), também temos
[
m_3<m_0.
]
Portanto, as restrições estritas corretas são:
[
oxed{m_4<m_i (i=0,1,2,3),quad m_1<m_0,quad m_3<m_2,quad m_3<m_0.}
]

## 3. Normalização afim e cinco ordens

Como (m_0>m_4), a transformação
[
mmapstorac{m-m_4}{m_0-m_4}
]
preserva a ordem e permite normalizar (m_4=0,m_0=1). As outras três inclinações ficam em (0,1), com restrições (m_1<1), (m_3<m_2), (m_3<1).

Há exatamente cinco ordens estritas compatíveis:
1. (m_1<m_3<m_0<m_2);
2. (m_1<m_3<m_2<m_0);
3. (m_3<m_1<m_0<m_2);
4. (m_3<m_1<m_2<m_0);
5. (m_3<m_2<m_1<m_0).

A lista resulta da enumeração das extensões lineares das três relações (m_1<m_0), (m_3<m_2), (m_3<m_0). Igualdades entre inclinações formam fronteiras adicionais e devem ser analisadas separadamente em sequências assintóticas.

## 4. Estado lógico e cautelas

A fórmula anterior de determinante tinha sinal invertido, invalidando as quatro câmaras e a normalização m0=0,m4=1. Uma dedução intermediária também inverteu o sinal de q2; a afirmação temporária de uma única ordem foi retirada.

A normalização correta é (m_4=0,m_0=1), com cinco ordens acima. Isso é apenas uma redução combinatória das inclinações, não prova viabilidade nem inviabilidade.

Antes de qualquer busca ou conclusão:
- reescrever todas as condições de cruzamento com as fórmulas corrigidas;
- verificar os parâmetros interiores dos cruzamentos com S6;
- verificar distinção dos pontos e ausência de concorrência tripla;
- não reutilizar testemunhos, testes ou conclusões das câmaras antigas.

**Conclusão:** a classificação correta no regime v<0 contém cinco ordens estritas, não quatro nem uma. A6 permanece em aberto.
