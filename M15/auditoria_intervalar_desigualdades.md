# M15 — certificado intervalar das desigualdades de incidência

Data: 11/12/2026

## Resultado

O novo verificador `M15/verificadores/verificar_desigualdades_intervalares.py` certifica, por aritmética intervalar racional, todas as 338 desigualdades estritas necessárias à ordenação dos cruzamentos nas 15 retas-suporte da configuração candidata.

Saída da execução independente:

- 338/338 desigualdades aprovadas;
- cada limite inferior intervalar racional é estritamente maior que (67/100);
- menor limite inferior observado: aproximadamente 0,6797426225451326;
- caso mais próximo do limite: reta interna 2, cruzamento com a reta 15, segunda desigualdade.

O valor decimal é apenas uma apresentação do limite racional exato calculado pelo programa. A decisão de sinal é feita pela comparação exata entre frações, não por ponto flutuante.

## Método de certificação

1. Enclausuramento racional de (pi) pela fórmula de Machin:
   [
   pi=16arctan(1/5)-4arctan(1/239).
   ]
   Cada arco-tangente é limitado por somas parciais consecutivas da série alternada.
2. Seno e cosseno em múltiplos de (pi/16) são limitados por séries de Taylor alternadas, após redução ao intervalo ([0,pi/2]). A monotonicidade de seno e cosseno nesse intervalo permite usar os extremos do intervalo racional do argumento.
3. Soma, subtração, multiplicação e divisão são executadas com intervalos de `Fraction`. Os denominadores foram verificados como intervalos que não contêm zero.
4. Cada expressão das 338 condições é aceita somente se seu limite inferior racional for maior que (67/100).

As séries usadas estão no regime de termos decrescentes, de modo que o resto é limitado pelo primeiro termo omitido. A aritmética racional preserva o caráter rigoroso dos enclausuramentos.

## Escopo e limitações

Este resultado fecha a certificação dos sinais das 338 desigualdades de incidência. Não substitui a verificação dos 455 determinantes de triplas nem a auditoria geométrica final da construção por retas-suporte e da escolha dos segmentos finitos.

Os 455 determinantes continuam registrados como não nulos na auditoria simbólica anterior, mas não foram incluídos neste novo certificado intervalar. Portanto, M15 ainda não deve ser promovido a teorema até concluir essas verificações e revisar a correspondência entre as condições algébricas e a admissibilidade da trajetória.

## Reprodução

```bash
python M15/verificadores/verificar_desigualdades_intervalares.py
```

O verificador não depende de bibliotecas externas: usa apenas a biblioteca padrão do Python.
