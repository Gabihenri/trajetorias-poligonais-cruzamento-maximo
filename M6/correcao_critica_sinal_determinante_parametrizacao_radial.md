# Correção definitiva dos sinais na parametrização radial — M6

**Data:** 11/12/2026  
**Estado:** versão corrigida; consultar também o certificado racional de admissibilidade.

## 1. Convenção correta

Para (P_i=(y_i m_i,y_i)) e ([P_i,P_j]=x_i y_j-y_i x_j),
[
[P_i,P_j]=y_i y_j(m_i-m_j).
]
Com (y=(A,-B,C,-D,E)), (A,ldots,E>0), e (P_5=(0,0)):
[
egin{aligned}
h_0&=AE(m_0-m_4),&h_1&=-BE(m_1-m_4),\
h_2&=CE(m_2-m_4),&h_3&=-DE(m_3-m_4),\
q_1&=-AB(m_0-m_1),&
q_2&=-BC(m_1-m_2),&
q_3&=-CD(m_2-m_3).
end{aligned}
]

## 2. Sinais corretos

Os cruzamentos (S_icap S_5), para i=1,2,3, exigem
[
q_i(q_i+h_i-h_{i-1})<0.
]
Como (h_0,h_1,h_2,h_3) alternam sinais, resulta
[
operatorname{sgn}(q_i)=operatorname{sgn}(h_{i-1}),
]
não o sinal oposto que constava em documentos anteriores.

Escolhendo por reflexão (h_0>0):
[
(h_0,h_1,h_2,h_3)=(+,-,+,-),quad
(q_1,q_2,q_3)=(+,-,+).
]
Os h_i implicam (m_i>m_4) para i=0,1,2,3. Os q_i implicam
[
m_1>m_0,quad m_1>m_2,quad m_3>m_2.
]
No regime (v=[P_0,P_3]<0), como (v=-AD(m_0-m_3)), obtemos (m_0>m_3). Portanto:
[
oxed{m_4<m_2<m_3<m_0<m_1.}
]
Normalizando por transformação afim positiva:
[
m_4=0,quad m_1=1,quad 0<m_2<m_3<m_0<1.
]

## 3. Correções aos documentos anteriores

Ficam invalidadas as deduções que usavam ((q_1,q_2,q_3)=(-,+,-)), as quatro câmaras derivadas disso e a lista de condições automáticas baseada nesses sinais. Não usar os antigos resultados de viabilidade associados a essas câmaras.

## 4. Construção racional de verificação

O documento `M6/certificado_racional_admissibilidade_dez_cruzamentos.md` apresenta uma trajetória com
[
(m_0,m_1,m_2,m_3,m_4)=(9/10,1,7/10,17/20,0),
]
dez cruzamentos próprios e distintos, confirmando a consistência da ordenação corrigida.

**Conclusão:** a ordem correta no regime analisado é (m_4<m_2<m_3<m_0<m_1). A correção não resolve o ótimo angular (A_6).
