# M8 — Caso A: fórmula afim dos cruzamentos sobre S8

## 1. Representação dos suportes

Escolha um sistema de coordenadas (possivelmente oblíquo) cuja direção do eixo x não seja paralela a nenhuma das direções-limite consideradas. Assim, os suportes podem ser escritos como
[
L_i^{(n)}: y=m_i^{(n)}x+b_i^{(n)}.
]

Para i=4,5,6, a interseção com L8 é
[
x_{i8}^{(n)}=
\frac{b_8^{(n)}-b_i^{(n)}}{m_i^{(n)}-m_8^{(n)}}.
]
O denominador tem limite não nulo porque as direções-limite de S4,S5,S6 são distintas da direção-limite de S8.

## 2. Diferenças que determinam a ordem

Para i,j em {4,5,6},
[
x_{i8}^{(n)}-x_{j8}^{(n)}
=
\frac{
(b_8-b_i)(m_j-m_8)
-(b_8-b_j)(m_i-m_8)
}{
(m_i-m_8)(m_j-m_8)
}.
]
Os índices n foram omitidos no lado direito para legibilidade.

Como os denominadores têm sinais eventualmente constantes e não nulos, a ordem dos cruzamentos é determinada pelo sinal do numerador correspondente.

As seis células de ordem são:
[
x_{48}<x_{58}<x_{68},\
x_{48}<x_{68}<x_{58},\
x_{58}<x_{48}<x_{68},\
x_{58}<x_{68}<x_{48},\
x_{68}<x_{48}<x_{58},\
x_{68}<x_{58}<x_{48}.
]
Em cada sequência, após extração de subsequência, uma dessas ordens é fixa.

## 3. Condições de admissibilidade

A existência de cruzamento próprio exige adicionalmente que cada interseção esteja no interior dos dois segmentos finitos, não apenas dos suportes. Em particular, os parâmetros afins em S8 correspondentes aos três x_i8 devem pertencer a (0,1), e os parâmetros nos segmentos S4,S5,S6 também devem pertencer a (0,1).

A ausência de concorrência tripla exige que os três pontos sejam distintos; a distinção já está codificada pelas desigualdades estritas entre os x_i8. Outros cruzamentos e possíveis concorrências precisam ser verificados separadamente.

## 4. O que a fórmula ainda não resolve

As direções-limite distintas garantem denominadores estáveis para as três interseções com S8. Contudo, os numeradores tendem a zero porque os cruzamentos convergem a P1*. A fórmula, portanto, descreve as escalas de deslocamento dos cruzamentos, mas não fornece por si só uma ordem universal.

A ordem precisa ser acoplada às condições de interioridade nos outros segmentos e às interseções X46, X47, X57, X68. Não há, nesta etapa, exclusão de qualquer uma das seis ordens.

## 5. Próxima etapa

Substituir os interceptos b_i pelas coordenadas dos vértices compartilhados e impor que cada parâmetro de interseção esteja estritamente entre 0 e 1. Isso produzirá desigualdades diretamente nas perturbações dos vértices, sem introduzir hipóteses artificiais sobre taxas de convergência.
