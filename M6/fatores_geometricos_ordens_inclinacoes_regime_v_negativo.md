> **SUPERADO — não usar as conclusões de sinais/ordenação deste documento.** A relação correta é sgn(q_i)=sgn(h_{i-1}), e no regime v<0 resulta m4<m2<m3<m0<m1. Ver `M6/correcao_critica_sinal_determinante_parametrizacao_radial.md` e `M6/certificado_racional_admissibilidade_dez_cruzamentos.md`.

# Fatores geométricos nas quatro ordens — regime v<0, M6

**Data:** 11/12/2026  
**Classificação:** parametrização exata e diagnóstico computacional exploratório; sem prova de exclusão de câmaras.

## 1. Parametrização

Escreva
[
(y_0,y_1,y_2,y_3,y_4)=(A,-B,C,-D,E),qquad A,B,C,D,E>0,
]
e (m_i=x_i/y_i). Então
[
[P_i,P_j]=y_i y_j(m_j-m_i).
]
Em particular:
[
egin{aligned}
q_1&=-AB(m_1-m_0),&
q_2&=BC(m_1-m_2),&
q_3&=-CD(m_3-m_2),\
u&=AC(m_2-m_0),&
v&=-AD(m_3-m_0),&
w&=BD(m_3-m_1).
end{aligned}
]
E
[
h_0=AE(m_4-m_0),quad h_1=-BE(m_4-m_1),
]
[
h_2=CE(m_4-m_2),quad h_3=-DE(m_4-m_3).
]

## 2. Fatores repetidos no sistema de cruzamentos

As seis condições de cruzamento interno usam fatores repetidos. As reduções de sinais já provadas equivalem a:
[
egin{array}{lll}
q_1+w-v>0,&q_1+h_1-h_0<0,\
h_3-h_0+v<0,&h_3-h_1+w>0,\
q_2+q_3-w<0,&q_2+h_2-h_1>0,\
h_3-h_2+q_3<0,\
q_1+q_2-u<0,&q_3-v+u>0,\
q_3-w+q_2<0.
end{array}
]
Algumas condições são redundantes depois de se usarem as demais, mas devem ser mantidas na verificação integral.

Substituindo as fórmulas da seção 1, cada fator é uma forma linear em A,B,C,D,E para inclinações fixadas. Logo, para uma câmara de ordem fixa, a existência de módulos positivos satisfazendo os sinais pode ser estudada por um problema de viabilidade de desigualdades lineares homogêneas (introduzindo uma margem estrita normalizada).

## 3. Quatro câmaras e Plücker

As câmaras são:
- A: (m_0<m_2<m_1<m_3), com u>0,w>0;
- B: (m_0<m_2<m_3<m_1), com u>0,w<0;
- C: (m_2<m_0<m_1<m_3), com u<0,w>0;
- D: (m_2<m_0<m_3<m_1), com u<0,w<0.

Com t=−v>0:
[
uw=p_1p_3-p_2t.
]
Assim A,D exigem (t<p_1p_3/p_2), e B,C exigem (t>p_1p_3/p_2). Essa condição é consistente com as diferenças de inclinação em cada câmara e não exclui, por si só, nenhuma delas.

## 4. Diagnóstico computacional exploratório

Foi realizada busca aleatória sobre inclinações estritamente ordenadas em cada câmara e módulos positivos A,...,E, verificando diretamente os seis produtos determinantes de cruzamento. Foram encontrados exemplos numéricos para A e C; não foram encontrados exemplos para B e D na amostra executada.

**Interpretação correta:** isso é evidência exploratória dependente da amostragem, não certificado de inviabilidade de B ou D. Não há ainda certificado de Farkas, eliminação algébrica ou prova de que essas câmaras sejam vazias. Os exemplos encontrados também são apenas soluções para as condições internas examinadas; não certificam toda a admissibilidade M6, incluindo os demais pares, distinção de cruzamentos e ausência de concorrência tripla.

## 5. Próxima tarefa rigorosa

Para cada câmara, fixar as diferenças de inclinação (ou normalizá-las por escala), escrever os fatores da seção 2 como formas lineares em A,...,E e testar a viabilidade estrita por programação linear. Se uma câmara for inviável para todas as diferenças positivas, será necessário produzir um certificado simbólico uniforme (por exemplo, uma combinação de Farkas cujos coeficientes dependam das diferenças com sinal demonstrado). Um resultado numérico em uma malha não substitui esse certificado.

**Conclusão:** parametrização exata obtida e prioridade de investigação refinada para B e D. Nenhuma câmara foi matematicamente eliminada; A6 permanece em aberto.
