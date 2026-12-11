> **SUPERADO — não usar como fonte de sinais.** A leitura dos sinais de q_i foi invertida. A redução correta é registrada em `M6/certificado_racional_admissibilidade_dez_cruzamentos.md`: (m_4<m_2<m_3<m_0<m_1), e após normalização (0<m_2<m_3<m_0<m_1=1). As condições automáticas e a lista de cinco desigualdades deste documento também não são válidas como classificação final.

# Sistema determinantal corrigido e quatro ordens normalizadas — M6, padrão {1,3,5}

**Data:** 11/12/2026  
**Classificação:** redução algébrica exata das condições internas; sem prova de viabilidade global.

## 1. Normalização e ordenação

Com
[
[P_i,P_j]=y_i y_j(m_i-m_j),quad
(y_0,ldots,y_4)=(A,-B,C,-D,E),quad A,ldots,E>0,
]
os sinais previamente obtidos
[
(h_0,h_1,h_2,h_3)=(+,-,+,-),quad(q_1,q_2,q_3)=(-,+,-)
]
implicam
[
m_i>m_4 (i=0,1,2,3),quad m_1<m_0,quad m_2>m_1,quad m_3<m_2.
]
No regime v<0, (v=AD(m_3-m_0)<0), logo (m_3<m_0).

A transformação afim positiva permite normalizar (m_4=0,m_0=1). Defina
[
x=m_1,quad y=m_2,quad z=m_3.
]
As condições necessárias são
[
0<x<1,quad 0<z<1,quad y>x,quad y>z.
]
Não há condição deduzida que imponha (y<1). As quatro ordens estritas possíveis são:
[
x<z<y<1,quad z<x<y<1,quad
x<z<1<y,quad z<x<1<y.
]
A lista anterior de cinco ordens continha uma ordem incompatível com (m_2>m_1); foi corrigida.

## 2. Menores corrigidos

[
egin{aligned}
q_1&=AB(x-1),&q_2&=BC(y-x),&q_3&=CD(z-y),\
u&=AC(1-y),&v&=AD(z-1),&w&=BD(x-z),\
h_0&=AE,&h_1&=-BEx,\
h_2&=CEy,&h_3&=-DEz.
end{aligned}
]
Essas fórmulas satisfazem automaticamente a identidade de Plücker
[
q_1q_3-uw+vq_2=0.
]

## 3. Condições dos cruzamentos internos

As nove expressões distintas das seis condições de cruzamento, após identificar o fator repetido (q_2+q_3-w), são:
[
egin{array}{lll}
F_1=q_1+w-v>0,&F_2=q_1+h_1-h_0<0,\
F_3=h_3-h_0+v<0,&F_4=h_3-h_1+w>0,\
F_5=q_2+q_3-w<0,&F_6=q_2+h_2-h_1>0,\
F_7=h_3-h_2+q_3<0,&F_8=q_1+q_2-u<0,\
F_9=q_3-v+u>0.
end{array}
]
Substituindo:
[
egin{aligned}
F_1&=AB(x-1)+BD(x-z)+AD(1-z),\
F_2&=AB(x-1)-BEx-AE,\
F_3&=AD(z-1)-AE-DEz,\
F_4&=BD(x-z)+BEx-DEz,\
F_5&=BC(y-x)+CD(z-y)-BD(x-z),\
F_6&=BC(y-x)+CEy+BEx,\
F_7&=CD(z-y)-CEy-DEz,\
F_8&=AB(x-1)+BC(y-x)-AC(1-y),\
F_9&=CD(z-y)+AD(1-z)+AC(1-y).
end{aligned}
]

## 4. Três desigualdades automáticas

Sob (0<x<1), (0<z<1), (y>x>0), (y>z>0):
- (F_2<0), pois os três termos são negativos;
- (F_3<0), pois (AD(z-1)<0) e os outros termos também;
- (F_6>0), pois os três termos são positivos;
- (F_7<0), pois (z-y<0) e os outros termos também.

Portanto, na verdade **quatro** das nove condições distintas são automáticas. Restam apenas:
[
oxed{F_1>0,quad F_4>0,quad F_5<0,quad F_8<0,quad F_9>0.}
]
A condição (F_5<0) também representa o fator repetido na condição de cruzamento S2∩S4.

## 5. Separação útil pelo nível de y

Se (y<1), então (1-y>0) e
[
F_9=CD(z-y)+AD(1-z)+AC(1-y)
]
é competição entre um termo negativo e dois positivos.
Se (y>1), então (1-y<0), e
[
F_8=AB(x-1)+BC(y-x)+AC(y-1)
]
é competição entre um termo negativo e dois positivos, enquanto F9 tem dois termos negativos e um positivo.

Assim, a análise pode ser dividida em duas regiões (y<1) e (y>1), e em cada uma das duas ordens relativas x<z ou z<x. O caso de fronteira y=1 exige análise separada para sequências-limite, mas não pertence às ordens estritas.

## 6. Estado lógico

A redução para cinco desigualdades não prova que exista uma solução: ainda faltam as condições de cruzamento com S6, distinção dos pontos de interseção e ausência de concorrência tripla. Também não prova que as cinco desigualdades sejam incompatíveis.

**Conclusão:** a parametrização foi corrigida, há quatro ordens estritas e quatro condições internas são automáticas. A questão de A6 permanece em aberto.
