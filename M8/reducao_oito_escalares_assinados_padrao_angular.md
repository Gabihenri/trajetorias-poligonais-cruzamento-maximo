# M8 — redução do padrão angular exato a oito escalares assinados

## 1. Vetores no padrão angular-limite

No padrão exato, escreva:
[
v_1=(a_1,0),quad v_2=(a_2,0),
]
[
v_3=\frac{b_1}{\sqrt2}(1,1),quad
v_4=\frac{b_2}{\sqrt2}(1,1),
]
[
v_5=(0,c_1),quad v_6=(0,c_2),
]
[
v_7=\frac{d_1}{\sqrt2}(-1,1),quad
v_8=\frac{d_2}{\sqrt2}(-1,1),
]
onde (a_i,b_i,c_i,d_i\in\mathbb R\setminus\{0\}). Os módulos são os comprimentos e os sinais codificam a orientação efetiva.

Essa escrita absorve os 256 padrões de sinais em oito escalares não nulos. A rotação/reflexão já foi fixada pela escolha dos quatro eixos.

## 2. Determinantes entre grupos

Para os representantes unitários
[
h=(1,0),quad q=(1,1)/\sqrt2,quad
k=(0,1),quad r=(-1,1)/\sqrt2,
]
temos:
[
[h,q]=[h,k]=1,\
[h,r]=1/\sqrt2,quad[q,k]=1/\sqrt2,\
[q,r]=1,quad[k,r]=1/\sqrt2.
]
Assim, para vetores de grupos distintos, cada determinante é o produto dos dois escalares assinados vezes a constante positiva correspondente. Dentro do mesmo grupo, o determinante é zero no padrão exato.

## 3. Fórmula das somas parciais por blocos

Defina:
[
A=a_1+a_2,quad B=b_1+b_2,quad
C=c_1+c_2,quad D=d_1+d_2.
]
Então os deslocamentos entre os blocos são:
[
V_H=Ah,quad V_Q=Bq,quad V_K=Ck,quad V_R=Dr.
]
Para um par que atravessa blocos, (R_{ij}) é a soma de:
- a cauda do bloco de (i);
- todos os blocos intermediários;
- a cabeça do bloco de (j) não entra em (R_{ij}), pois (R_{ij}=P_{j-1}-P_{i-1}).

Dentro de um mesmo bloco, os segmentos são paralelos no padrão exato, de modo que a fórmula de interseção por divisão não se aplica diretamente. Isso é esperado: a configuração-limite é degenerada em direções.

## 4. Restrição imediata: blocos não podem ser tratados como segmentos únicos

Embora as somas (A,B,C,D) determinem os deslocamentos totais dos blocos, não substituem os escalares individuais. Os cruzamentos entre segmentos de blocos diferentes dependem da posição de cada segmento dentro do bloco e, portanto, de (a_1,a_2,ldots,d_2) separadamente.

Também não é lícito exigir que todos os oito segmentos cruzem no padrão angular exato: segmentos de um mesmo bloco são paralelos, enquanto as trajetórias admissíveis quase ótimas só exigem cruzamentos entre pares não consecutivos com direções ligeiramente distintas. O padrão exato serve apenas para estudar limites e sinais.

## 5. Auditoria computacional exploratória

Uma busca aleatória preliminar, com comprimentos amostrados em escala logarítmica, não encontrou vetor de oito comprimentos que satisfizesse simultaneamente os 21 cruzamentos no padrão angular exato, em nenhum dos padrões de sinais testados.

Isso não é prova:
- a amostragem é finita;
- o espaço de razões de comprimentos é não compacto;
- a igualdade angular torna os pares dentro dos blocos paralelos;
- uma sequência quase ótima pode ter perturbações angulares e comprimentos em escalas acopladas.

Não se conclui inviabilidade do supremo a partir desse teste.

## 6. Próxima redução útil

A análise assintótica deve separar:
1. segmentos com comprimento normalizado convergindo a valor positivo;
2. segmentos cujo comprimento normalizado tende a zero;
3. segmentos cuja razão de comprimento diverge antes da normalização comum.

Para cada estrato, as perturbações angulares (delta_i) devem ser comparadas com as escalas dos comprimentos. O próximo passo é escolher uma normalização compacta (por exemplo, (max_i\ell_i=1)) e estudar os subconjuntos de índices com comprimento-limite positivo.
