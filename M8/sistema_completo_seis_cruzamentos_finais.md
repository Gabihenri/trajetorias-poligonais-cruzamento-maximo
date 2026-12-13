# M8 — sistema completo dos seis cruzamentos finais

## Variáveis e alturas

Defina (s_j=q_jr_j), com (q_j>0). Para denominadores não nulos:
[
H_j=\frac{s_j-s_{j+1}}{r_j-r_{j+1}},
\qquad
H_{jk}=\frac{s_j-s_k}{r_j-r_k}.
]
A altura (H_j) é a do vértice compartilhado por (S_j,S_{j+1}); (H_{jk}) é a altura da interseção dos suportes de (S_j,S_k). Não confundir nenhuma delas com (q_j).

## Intervalos verticais dos segmentos

No ramo analisado, os sinais já estabelecidos são
[
H_3<0, H_4>0, H_5<0, H_6>0, H_7<0, H_8>0.
]
Os intervalos verticais efetivamente ocupados pelos segmentos são:
[
I_4=(H_3,H_4),\
I_5=(H_5,H_4),\
I_6=(H_5,H_6),\
I_7=(H_7,H_6),\
I_8=(H_7,H_8).
]
Não há ordem conhecida entre (H_3,H_5,H_7), nem entre (H_4,H_6,H_8). Portanto, não substituir máximos ou mínimos por uma altura específica sem prova adicional.

## Sistema necessário para os seis pares finais

O cruzamento próprio de (S_j,S_k) exige (H_{jk}\in I_j\cap I_k). Explicitamente:

### Par (4,6)
[
H_{46}>H_3,\quad H_{46}>H_5,\quad
H_{46}<H_4,\quad H_{46}<H_6.
]

### Par (4,7)
[
H_{47}>H_3,\quad H_{47}>H_7,\quad
H_{47}<H_4,\quad H_{47}<H_6.
]

### Par (4,8)
[
H_{48}>H_3,\quad H_{48}>H_7,\quad
H_{48}<H_4,\quad H_{48}<H_8.
]

### Par (5,7)
[
H_{57}>H_5,\quad H_{57}>H_7,\quad
H_{57}<H_4,\quad H_{57}<H_6.
]

### Par (5,8)
[
H_{58}>H_5,\quad H_{58}>H_7,\quad
H_{58}<H_4,\quad H_{58}<H_8.
]

### Par (6,8)
[
H_{68}>H_5,\quad H_{68}>H_7,\quad
H_{68}<H_6,\quad H_{68}<H_8.
]

São 24 desigualdades estritas. Substituindo (s_j=q_jr_j), cada termo (H_{jk}) e (H_j) fica racional em (q,r). Para eliminar denominadores, é indispensável separar os sinais de (r_j-r_k) e (r_j-r_{j+1}); multiplicar sem essa separação pode inverter incorretamente as desigualdades.

## Estado lógico

Este sistema é uma tradução necessária das seis incidências de cruzamento no ramo e na normalização já estabelecidos. Ainda não prova incompatibilidade nem viabilidade conjunta. Também não incorpora sozinho todas as condições dos cruzamentos entre os segmentos iniciais e finais.

## Próxima etapa

1. Substituir (s_j=q_jr_j) em todas as 24 desigualdades.
2. Separar os casos de sinais dos denominadores, excluindo (r_j=r_k) e (r_j=r_{j+1}) no ramo não degenerado; tratar paralelismo e coincidência à parte.
3. Combinar com (H_3<0,H_5<0,H_7<0), (H_4,H_6,H_8>0), e as magnitudes positivas já provadas.
4. Procurar primeiro uma contradição algébrica independente da escolha dos parâmetros; se não houver, testar viabilidade numérica sem confundir uma testemunha do sistema reduzido com uma trajetória admissível completa.
