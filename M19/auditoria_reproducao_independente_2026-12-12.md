# Auditoria independente de reprodutibilidade — M19

Data: 2026-12-12  
Branch: `integracao/quarto-publicacoes`

## Escopo

Foi feita uma reprodução independente da certificação intervalar da candidata de 19 segmentos. O verificador original em `M19/verificadores/verificar_M19_intervalos_racionais.py` foi inspecionado; suas fórmulas para o parâmetro de interseção e para o determinante de concorrência de três suportes são coerentes com a geometria. A execução literal do script original excedeu o limite de tempo do ambiente, portanto não é reportada como executada com sucesso.

## Reprodução racional otimizada

Foi executada uma implementação equivalente com aritmética exata de `Fraction`, mantendo as mesmas coordenadas racionais dos offsets e as mesmas 969 + 272 condições geométricas. Para reduzir o custo, foram usados:
- limites de Machin para pi com 30 termos em arctan(1/5) e 8 termos em arctan(1/239);
- Taylor alternado de seno e cosseno com 12 termos.

A redução de precisão permanece rigorosa. Para arctan, os termos são alternados e decrescentes. Para seno, em `[0, pi/2]`, os módulos dos termos já decrescem desde o início. Para cosseno, embora os primeiros módulos possam crescer, a cauda a partir de k=12 é estritamente decrescente, pois a razão entre termos consecutivos é no máximo `(pi/2)^2/(26*25) < 1`. Assim, o primeiro termo omitido fornece um limite válido para o resto alternado. A monotonicidade de seno e cosseno em `[0, pi/2]` permite formar os intervalos trigonométricos usando os extremos corretos.

## Resultado efetivo da execução

Saída obtida:

```text
M=19 interval certificate: PASS
pi interval width: 8.747e-42
triple determinants certified: 969/969
minimum determinant margin (lower bound): 0.0108017143598
interior orderings certified: 272/272
minimum ordering margin (lower bound): 153.380462297
finite endpoints: t=-10 and t=10 certified
```

Todas as decisões de sinal foram feitas com frações exatas; os valores decimais acima são apenas apresentação das margens já certificadas racionalmente.

## Conclusão matemática

A reprodução independente certifica:
1. ausência de concorrência de quaisquer três suportes;
2. as 272 ordenações estritas necessárias para que cada suporte interno seja atravessado pelos suportes não vizinhos entre seus vértices adjacentes;
3. a inclusão de todos os cruzamentos dos suportes extremos nos trechos finitos definidos por os parâmetros `t=-10` e `t=10`.

Logo, a construção de 19 segmentos é admissível. Como as direções dos suportes são `theta_i=(i-1)pi/20`, a menor separação angular entre segmentos não consecutivos é `pi/10`. A cota superior geral para M=19 é também `sin(pi/10)`. Portanto:

[
A_{19}=sin(pi/10),
]

e o supremo é atingido.

## Limitação de proveniência

Esta validação é uma reprodução independente otimizada, não uma execução bem-sucedida do arquivo original remoto. O script original excedeu o limite de tempo; esta distinção deve permanecer registrada. A reprodução foi realizada em ambiente Python local do processo de auditoria, sem alteração de `main`.

