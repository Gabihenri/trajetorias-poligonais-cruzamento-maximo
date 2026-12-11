# Auditoria independente da família-limite de M8 — correção necessária

**Status: certificado de admissibilidade aprovado; conclusão angular originalmente anunciada não validada.**

## 1. Execução do verificador

O arquivo `M8/verificadores/verificar_familia_limite_A8.py` foi executado com SymPy e aritmética racional exata. Todas as asserções passaram:

- 21 pares não consecutivos e 42 produtos estritos de separação lateral;
- 210 comparações para distinguir os 21 pontos de cruzamento;
- 126 testes de não incidência de uma terceira reta-suporte em um ponto de cruzamento;
- 7 determinantes de direções consecutivas não identicamente nulos;
- 8 segmentos não degenerados para todo epsilon suficientemente pequeno e positivo.

A lógica de uniformização é válida: há um número finito de polinômios; cada condição estrita tem primeiro coeficiente não nulo com sinal apropriado, e cada condição de não incidência/distinção tem numerador não identicamente nulo. Portanto pode-se escolher um epsilon_0 positivo comum, menor que todas as raízes positivas relevantes suficientemente próximas de zero.

**Conclusão válida:** a família define trajetórias admissíveis para todo epsilon positivo suficientemente pequeno.

## 2. Erro na conclusão sobre o limite angular

O segmento (S_2) colapsa na configuração-base. Para epsilon positivo, seu vetor é
[
P_2(e)-P_1(e)=e(U_2-U_1).
]
Logo sua direção não é determinada pelo vetor-base nulo, mas por (U_2-U_1).

Com os dados publicados:
[
U_2-U_1=
left(\frac{249103}{62500},\frac{7883}{1000000}\right)
=\frac1{10^6}(3985648,7883).
]
Assim, a direção-limite de (S_2), módulo pi, é
[
\alpha=\arctan\left(\frac{7883}{3985648}\right)
\approx0.11332210997^\circ,
]
e não zero.

As demais direções-limite são:
[
(0,\alpha,\pi/4,\pi/4,\pi/2,\pi/2,3\pi/4,3\pi/4)
\pmod\pi.
]
O menor afastamento angular entre pares não consecutivos é, portanto, (\pi/4-\alpha), ocorrido entre (S_2) e (S_4) (também (S_2) e (S_8), módulo pi). Consequentemente,
[
\lim_{e\to0^+}a(P(e))
=\sin\left(\frac\pi4-\alpha\right)
\approx0.7057068521870622,
]
que é estritamente menor que
[
\frac{\sqrt2}{2}\approx0.7071067811865476.
]

## 3. Correção do estado matemático

A família publicada **não** prova (A_8\ge\sqrt2/2). Ela prova a existência de uma família admissível com limite funcional
[
\sin\left(\frac\pi4-\arctan\frac{7883}{3985648}\right).
]
Portanto o enunciado (A_8=\sqrt2/2), assim como a afirmação de que a construção fecha a cota inferior, deve ser suspenso até encontrar uma perturbação cuja direção do segmento colapsado esteja exatamente alinhada com a classe angular desejada, ou uma nova família com outro limite.

A cota superior angular (A_8\le\sqrt2/2) é uma questão separada e não é invalidada por esta correção. A não atingibilidade também deve permanecer sob auditoria independente da rigidez angular usada no argumento.

## 4. Próxima tarefa

Resolver as restrições de primeira ordem com a condição adicional exata
[
\det(U_2-U_1,(1,0))=0
]
(ou a orientação equivalente após rotação), preservando simultaneamente os 42 sinais estritos, as distinções dos cruzamentos e as exclusões de terceira reta. Não arredondar uma direção que precisa ser exatamente limite.

