# M8 — obstrucao exata do bloco S7 para a testemunha racional

## 1. Teste angular obrigatorio

A testemunha central anterior tinha:
[
A=\frac5{21},\quad B=1,\quad K_{47}=Ab+a(1-B)=\frac17>0.
]
No regime quase otimo, a direcao de (v_7) deve tender a (3\pi/4) modulo (\pi). Em particular, para uma aproximacao suficientemente proxima, as coordenadas (m,n) tem sinais opostos: (mn<0).

Os cruzamentos (4,7) exigem:
[
0<\beta_{47}=\frac{K_{47}}{D_{47}}<1,
\quad D_{47}=bm-an.
]
Como (K_{47}>0), necessariamente (D_{47}>0).

## 2. Primeiro quadrante de sinais: m<0, n>0

Como (a,b>0),
[
D_{47}=bm-an<0.
]
Isto contradiz (D_{47}>0). Logo esse sentido do vetor e impossivel.

## 3. Segundo sentido: m>0, n<0

A diferenca que controla a condicao (\gamma_{47}<1) e:
[
D_{47}-G_{47}
=(1-B)m+An.
]
Com (B=1), resulta:
[
D_{47}-G_{47}=An<0
]
pois (A>0) e (n<0).

Mas, como (D_{47}>0), a condicao
[
0<\gamma_{47}=G_{47}/D_{47}<1
]
exige (D_{47}-G_{47}>0). Contradicao.

## 4. Conclusao

Para a testemunha central especifica, nao existe vetor (v_7=(m,n)) no cone angular correto (mn<0) que satisfaca simultaneamente os cruzamentos proprios (1,7) e (4,7).

Isso **nao** elimina o ramo central p>0 em geral, nem prova (A_8<\sqrt2/2). Elimina apenas a testemunha racional escolhida como ponto-base para completar S7/S8.

O teste numerico anterior que encontrou viabilidade para (m,n>0) nao era relevante para a aproximacao angular otima, pois colocava (v_7) na classe direcional errada. A orientacao angular deve ser imposta antes de qualquer LP ou busca numerica.

## 5. Proximo passo

Retomar a escolha dos parametros centrais impondo desde o inicio (K_{47}) e a compatibilidade de sinal com (D_{47}), juntamente com (D_{47}-G_{47}>0) no cone (m>0,n<0), ou a analise correspondente no cone oposto. A condicao geral e:
[
D_{47}-G_{47}=(1-B)m+An.
]
Para (m>0,n<0), e necessario (B<1) e
[
(1-B)m>A|n|.
]
Essa desigualdade deve ser incorporada ao sistema central antes de escolher outra testemunha.
