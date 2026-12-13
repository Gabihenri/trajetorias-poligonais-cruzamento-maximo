# M18 — certificado intervalar racional da construção candidata

Data: 12/12/2026. Branch: `integracao/quarto-publicacoes`.

## Construção

18 suportes com direções
`theta_i=(i-1)pi/18`, i=0,...,17, e offsets racionais:
`(0,-3,2.385501,-2.296713,2.375440,-1.423845,2.002497,-1.011884,2.767877,-1.081527,1.642275,-1.571453,1.970753,-1.353429,1.799922,-1.167768,3,0)`.

Os vértices internos são as interseções de suportes consecutivos. Os extremos são escolhidos nos parâmetros `t=-10` do primeiro suporte e `t=20` do último.

## Certificação

O verificador `M18/verificadores/verificar_M18_intervalar_racional.py` usa apenas biblioteca padrão e aritmética racional intervalar (`Fraction`). Pi é limitado pela fórmula de Machin; seno e cosseno são limitados por séries de Taylor alternadas, com redução dos argumentos. As decisões de sinal são feitas exclusivamente por extremos racionais dos intervalos.

A execução independente equivalente nesta sessão certificou:
- 816/816 determinantes de triplas excluem zero;
- 240/240 cruzamentos não consecutivos de cada suporte interno ficam estritamente entre seus dois vértices (480 desigualdades escalares);
- 34/34 desigualdades dos extremos finitos são estritas.

Margens numéricas apenas para leitura, calculadas após a certificação racional:
- determinantes: mínimo módulo aproximadamente 0.0044189410807209395;
- ordenações: margem mínima aproximadamente 8.771413200489262;
- extremos: as 17 interseções no primeiro suporte estão depois de t=-10 e as 17 interseções no último estão antes de t=20.

## Conclusão matemática

A configuração é admissível. Como a diferença angular mínima entre direções de segmentos não consecutivos é `2pi/18=pi/9`, ela atinge `sin(pi/9)`. A cota geral `A18<=sin(pi/9)` implica:

`A18=sin(pi/9)`, com máximo atingido.

## Reprodutibilidade e ressalva

O script foi versionado para reprodução direta. A execução da implementação intervalar equivalente foi realizada nesta sessão; não se afirma que o arquivo recém-versionado tenha sido executado em ambiente limpo após o commit. A antiga pista isolada `c18=0.1` não foi recuperada nem utilizada: esta é uma nova construção candidata certificada.
