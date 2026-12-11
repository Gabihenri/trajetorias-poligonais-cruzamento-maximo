# Correção: sistema das câmaras v<0 é bilinear, não linear

**Data:** 11/12/2026  
**Classificação:** correção algébrica exata. Invalida a proposta de programação linear direta nos módulos.

## 1. Erro identificado

Na parametrização
[
P_i=(y_i m_i,y_i),quad
(y_0,ldots,y_4)=(A,-B,C,-D,E),
]
os menores são
[
[P_i,P_j]=y_i y_j(m_j-m_i).
]
Como (y_i y_j) é produto de dois módulos, as quantidades q,h,u,v,w são bilineares nos módulos, e não lineares. Exemplos:
[
q_1=-AB(m_1-m_0),qquad h_0=AE(m_4-m_0).
]
Consequentemente, cada fator das condições de cruzamento é uma forma quadrática (soma de monômios bilineares), não uma forma linear em A,...,E. O teste de programação linear proposto anteriormente não representa o problema original.

## 2. Normalização legítima das inclinações

Como (m_4>m_i) para i=0,...,3, podemos aplicar a transformação afim comum
[
mlongmapsto rac{m-m_0}{m_4-m_0},
]
que preserva todas as diferenças de inclinação até um fator positivo. Assim:
[
m_0=0,qquad m_4=1.
]
Escreva
[
x=m_1,quad y=m_2,quad z=m_3.
]
No regime v<0, temos (z>0). As quatro câmaras tornam-se:
- A: (0<y<x<z<1);
- B: (0<y<z<x<1);
- C: (y<0<x<z<1);
- D: (y<0<z<x<1).

Essa normalização é válida porque (m_4-m_0>0); não altera os sinais dos menores.

## 3. Menores normalizados

Com módulos positivos A,B,C,D,E:
[
egin{aligned}
q_1&=-ABx,&q_2&=BC(x-y),&q_3&=-CD(z-y),\
u&=ACy,&v&=-ADz,&w&=BD(z-x),\
h_0&=AE,&h_1&=-BE(1-x),\
h_2&=CE(1-y),&h_3&=-DE(1-z).
end{aligned}
]
A identidade de Plücker é automaticamente satisfeita por essa parametrização.

## 4. Dez fatores estritos

As condições necessárias dos cruzamentos internos são exatamente:
[
egin{array}{ll}
F_1=q_1+w-v>0,&F_2=q_1+h_1-h_0<0,\
F_3=h_3-h_0+v<0,&F_4=h_3-h_1+w>0,\
F_5=q_2+q_3-w<0,&F_6=q_2+h_2-h_1>0,\
F_7=h_3-h_2+q_3<0,&F_8=q_1+q_2-u<0,\
F_9=q_3-v+u>0,&F_{10}=q_3-w+q_2<0.
end{array}
]
Substituindo os menores, por exemplo:
[
F_1=-ABx+BD(z-x)+ADz,
]
[
F_2=-ABx-BE(1-x)-AE,
]
[
F_3=-DE(1-z)-AE-ADz,
]
[
F_4=-DE(1-z)+BE(1-x)+BD(z-x).
]
Os demais fatores são obtidos pelas substituições da seção 3. Todos são quadráticos nos módulos. Observe que (F_2<0) e (F_3<0) são automáticos para módulos positivos e (0<x,z<1); isso reduz o sistema efetivo.

## 5. Redução adicional imediata

A condição (F_1>0), dividida por D>0, equivale a
[
A z+D z? 
]
**Forma correta, sem divisão ambígua:**
[
ADz+BD(z-x)>ABx.
]
Como (z-x) pode ser positivo nas câmaras A,C e negativo em B,D, essa desigualdade distingue naturalmente os casos. Em A,C, (z-x>0), então
[
ADz+BD(z-x)>ABx
]
é uma restrição positiva entre os módulos. Em B,D, (z-x<0), e a condição exige
[
ADz>ABx+BD(x-z).
]
Essa é uma diferença estrutural real entre as câmaras.

Também (F_3<0) é automático:
[
-DE(1-z)-AE-ADz<0.
]
E (F_2<0) é automático:
[
-ABx-BE(1-x)-AE<0.
]
Portanto, duas das dez desigualdades não restringem os parâmetros além da positividade e da ordenação já assumidas.

## 6. Estado lógico corrigido

- A normalização (m_0=0,m_4=1) é válida.
- A parametrização dos menores é exata.
- O sistema é bilinear nos módulos, não linear.
- As condições F2 e F3 são automáticas.
- A distinção entre (z-x>0) e (z-x<0) fornece uma separação útil entre A/C e B/D.
- Não há prova de viabilidade ou inviabilidade global de qualquer câmara.
- A alegação anterior de testes de programação linear e seus resultados amostrais fica invalidada; não deve ser usada.

**Conclusão:** a investigação deve prosseguir com desigualdades bilineares, normalização de escala dos módulos e, se útil, substituições por razões positivas. A6 permanece em aberto.
