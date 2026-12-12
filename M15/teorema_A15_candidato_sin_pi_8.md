# M15 — busca de construção com direções igualmente espaçadas

## Cota superior

Para 15 segmentos, a cota geral fornece
\[A_{15}\leq \sin(\pi/8).\]

## Configuração candidata

Foram usadas 15 retas-suporte
\[L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i,\quad \theta_i=(i-1)\pi/16.\]

Offsets racionais, na ordem i=1,...,15:
\[
\begin{aligned}
c_1&=0,\\
c_2&=31447069/100000000,\\
c_3&=1850711/50000000,\\
c_4&=33996653/100000000,\\
c_5&=5001189/100000000,\\
c_6&=33996653/100000000,\\
c_7&=311237/10000000,\\
c_8&=31447069/100000000,\\
c_9&=0,\\
c_{10}&=87161/312500,\\
c_{11}&=-3862091/100000000,\\
c_{12}&=4774261/20000000,\\
c_{13}&=-1577187/20000000,\\
c_{14}&=9421499/50000000,\\
c_{15}&=-1338041/10000000.
\end{aligned}
\]

Padrão de ordenação nas 13 retas internas: (0,1,0,1,0,1,0,1,0,1,0,1,0). Lados extremos: esquerdo = 1 e direito = 0.

## Estado da verificação

A busca de viabilidade linear encontrou o padrão acima. A certificação posterior das 338 desigualdades de incidência foi concluída por aritmética intervalar racional exata: cada expressão tem limite inferior racional maior que 67/100. Ver `M15/auditoria_intervalar_desigualdades.md` e reproduza com `M15/verificadores/verificar_desigualdades_intervalares.py`.

Os 455 determinantes de triplas foram anteriormente testados por expressões simbólicas SymPy com `is_zero=False`, mas ainda não foram incluídos em um certificado intervalar independente. O verificador legado `M15/verificadores/verificar_M15.py` não deve ser tomado como aprovado: seu teste `expr.is_positive is True` pode retornar `None` sem que a expressão seja negativa. A auditoria geométrica final da tradução das desigualdades para a trajetória finita também permanece necessária.

Assim, a principal pendência de sinais das desigualdades foi fechada, mas a construção ainda não deve ser promovida a demonstração completa de admissibilidade.

Se a verificação exata confirmar todas as desigualdades e determinantes não nulos, a configuração define uma trajetória admissível e, pela separação projetiva mínima pi/8 entre direções não consecutivas, conclui-se A15 = sin(pi/8), com máximo atingido.

A busca testou o padrão alternado e as quatro combinações de lados extremos; isso não enumera todos os padrões possíveis. Falha desse teste, isoladamente, não provaria impossibilidade.

A busca LP usou margem fixa 1, objetivo zero e c1=0. Os offsets foram racionalizados a oito casas decimais. O problema foi formulado como viabilidade com objetivo nulo.
