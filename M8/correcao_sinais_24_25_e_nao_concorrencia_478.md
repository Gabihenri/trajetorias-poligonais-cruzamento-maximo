# M8 — correcao de sinais em (2,4) e (2,5), e restricao de nao concorrencia

## 1. Correcao obrigatoria

No arquivo anterior `desigualdades_escalares_24_25_47.md), os sinais dos parametros (t_{24}) e (t_{25}) foram calculados incorretamente. As conclusoes (y>0) e a desigualdade (ay-bx<-b) nao devem ser usadas. Esta nota substitui essas expressoes.

Na base ((v_3,v_5)), escreva
[
v_2=(x,y),quad v_4=(-a,-b),quad v_5=(0,1),
]
com (a,b>0), e (D=ay-bx).

## 2. Cruzamento (2,4) corrigido

Com (R_{24}=v_2+v_3=(x+1,y)), os parametros corretos sao
[
s_{24}=\frac{D-b}{D}=1-\frac bD,
qquad
t_{24}=\frac yD.
]
A condicao (0<s_{24},t_{24}<1) equivale a
[
oxed{D>b,qquad 0<y<D.}
]
Em particular (y>0), mas nao se deduz qualquer contradicao com (x<0). Como (D=ay-bx>b), obtemos
[
ay-bx>b.
]

## 3. Cruzamento (2,5) corrigido

Com (R_{25}=v_2+v_3+v_4=(x+1-a,y-b)), os parametros corretos sao
[
s_{25}=\frac{x+1-a}{x}
=1+\frac{1-a}{x},
]
[
t_{25}=\frac{(1-a)y+bx}{x}
=b+\frac{(1-a)y}{x}.
]
A condicao propria implica
[
oxed{x<-(1-a)<0}
]
e
[
oxed{0<b+\frac{(1-a)y}{x}<1.}
]
Como (x<0), a positividade de (t_{25}) equivale a
[
-bx>(1-a)y.
]
A desigualdade (t_{25}<1) deve ser mantida na forma fracionaria ou multiplicada por (x<0) com inversao do sinal.

## 4. Cruzamentos (4,7) e (4,8): nao concorrencia tripla

Os parametros (s_{47}) e (s_{48}) medem os pontos de cruzamento sobre o mesmo segmento (S_4), a partir de (P_3):
[
P_3+s_{47}v_4=P_6+t_{47}v_7,
]
[
P_3+s_{48}v_4=P_7+t_{48}v_8.
]
Como ambos os cruzamentos sao proprios, (s_{47},s_{48}\in(0,1)). A condicao de que nao ha concorrencia tripla dos segmentos (S_4,S_7,S_8) implica
[
oxed{s_{47}\ne s_{48}.}
]
Substituindo as expressoes:
[
\frac{[v_4+v_5+v_6,v_7]}{[v_4,v_7]}
\ne
\frac{[v_4+v_5+v_6+v_7,v_8]}{[v_4,v_8]}.
]
Esta e uma restricao exata adicional, mas a desigualdade nao determina qual dos dois parametros e maior.

## 5. Status e proximo passo

A correcao restaura a consistencia das condicoes (2,4) e (2,5); nao elimina a possibilidade do estrato. O proximo passo e combinar as desigualdades corrigidas para (v_2) com (2,6), e usar (s_{47}\ne s_{48}) na analise do bloco final. Nenhuma contradicao global foi obtida nesta etapa.
