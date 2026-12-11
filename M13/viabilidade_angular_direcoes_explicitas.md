# M13 — viabilidade angular da igualdade

## Resultado

A igualdade na cota superior
\[
A_{13}\leq\sin(\pi/7)
\]
não é obstruída pelas restrições angulares entre os segmentos pares e ímpares. Uma configuração explícita de direções que satisfaz todas as restrições é
\[
\boxed{\theta_i=(i-1)\frac{\pi}{14},\qquad i=1,\ldots,13.}
\]

As direções são consideradas módulo \(\pi\), pois os segmentos são não orientados para o funcional.

## Verificação

Para dois índices \(i<j\), a diferença angular é
\[
(j-i)\frac{\pi}{14}.
\]
A distância projetiva é
\[
d(i,j)=\min\left((j-i)\frac{\pi}{14},
\pi-(j-i)\frac{\pi}{14}\right).
\]
Se \(j-i=1\), os segmentos são consecutivos e o par não participa de \(a(P)\). Se \(j-i\geq2\), então
\[
d(i,j)\geq\frac{\pi}{7}.
\]
A igualdade ocorre, por exemplo, para pares com diferença de índices 2 ou 12. Portanto,
\[
\min_{j-i\geq2}|\sin(\theta_j-\theta_i)|
=\sin(\pi/7).
\]

Em particular, as sete direções ímpares são
\[
0,\frac{\pi}{7},\frac{2\pi}{7},\ldots,\frac{6\pi}{7},
\]
isto é, igualmente espaçadas no círculo projetivo, como exigido pelo caso de igualdade da cota. Cada direção par está no ponto médio do intervalo entre as duas direções ímpares vizinhas.

## Consequência lógica

O problema angular auxiliar está resolvido: existe uma sequência de 13 direções que satisfaz todas as desigualdades necessárias e realiza exatamente o valor \(\sin(\pi/7)\) no mínimo angular dos pares não consecutivos.

Isso **não prova** \(A_{13}=\sin(\pi/7)\), porque a admissibilidade geométrica depende também dos offsets das retas-suporte. É necessário escolher 13 retas com essas direções de modo que, para cada segmento, todas as interseções com retas não consecutivas estejam estritamente entre os vértices consecutivos que o delimitam (e, para os segmentos extremos, entre os limites definidos pelos extremos da trajetória). Também é necessário excluir concorrências triplas e cruzamentos coincidentes.

## Classificação

- **Demonstrado:** viabilidade angular da igualdade.
- **Demonstrado:** a sequência \(\theta_i=(i-1)\pi/14\) atinge o mínimo angular \(\sin(\pi/7)\) entre todos os pares não consecutivos.
- **Pendente:** viabilidade dos offsets e dos segmentos finitos.
- **Pendente:** admissibilidade completa e determinação de \(A_{13}\).

## Próximo problema

Com as direções fixadas, estudar o sistema de desigualdades lineares nos offsets das retas
\[
L_i:\ -\sin(\theta_i)x+\cos(\theta_i)y=c_i.
\]
As interseções \(L_i\cap L_j\) são funções lineares dos offsets \(c_i,c_j\) divididas por \(\sin(\theta_j-\theta_i)\). As condições de interioridade dos cruzamentos podem, portanto, ser expressas como desigualdades lineares após escolher uma orientação consistente para cada segmento. O objetivo é decidir a viabilidade exata desse sistema, antes de qualquer busca numérica.
