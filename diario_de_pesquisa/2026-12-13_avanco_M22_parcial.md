# Diário de pesquisa — avanço M22 (13/12/2026)

## Resultado matemático parcial

Foi provado que a cota superior para M22 é sin(pi/11) e que nenhuma
trajetória admissível pode atingir essa cota. A prova usa a rigidez dos
11 segmentos ímpares e dos 11 pares: na igualdade, ambos os conjuntos
de direções seriam 11-gonos regulares no círculo projetivo; a fase
relativa não pode ser positiva porque os 22 pares de direções vizinhas
não podem caber nas 21 adjacências da cadeia. Na fase zero, o
emparelhamento por direções iguais força S1 e S2 colineares; S4 teria
de cruzar ambos no mesmo ponto, contradizendo a distinção dos cruzamentos.

Foi também encontrada uma testemunha racional para M22 com ângulos
theta_i=m_i*pi/1100, m=(0,1,100,101,...,1000,1001), offsets registrados
em M22/estado_parcial_M22.md e extremos t=-11 em ambos os suportes
extremos.

Certificação intervalar racional:
- 1540/1540 determinantes de triplas excluem zero;
- 760/760 desigualdades interiores são estritas;
- 80/80 desigualdades extremas são estritas;
- margens inferiores: 0.0138914012668082, 10.6340707737608,
  0.214234626776742.

A menor separação angular não consecutiva é 99*pi/1100. Portanto:
sin(99*pi/1100) <= A22 <= sin(pi/11), com o limite superior não atingido.
O valor do supremo permanece em aberto; não afirmar A22=sin(pi/11)
antes de provar uma família admissível maximizante.

## Reprodução

A implementação intervalar independente foi executada em Python 3.13.5
e aprovada. SHA-256 do script local executado:
79a4c04bbbc706aa43e8d1ee782467225433da88c0a05191cff46a1586172ce9.
A execução direta do arquivo publicado no GitHub deve ser registrada em
checkout limpo.

## Próxima etapa

Procurar uma família perturbativa para M22 com epsilon tendendo a zero,
preservando as 210 interseções próprias distintas. A não atingibilidade
da cota já está provada; a lacuna é a construção de uma sequência
admissível com funcional tendendo a sin(pi/11).
