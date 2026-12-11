# M10 — dez segmentos

## Resultado principal

A cota superior universal é atingida:
[
A_{10}=\sin(36^\circ)=\frac{\sqrt{10-2\sqrt5}}4.
]
O máximo é atingido por uma trajetória de dez segmentos.

## Artefatos

- Demonstração: [demonstracao_A10_sin36_atingido.md](demonstracao_A10_sin36_atingido.md)
- Verificador simbólico: [verificar_A10.py](verificadores/verificar_A10.py)
- Auditoria da primeira tentativa simétrica: [auditoria_primeira_construcao_simetrica.md](auditoria_primeira_construcao_simetrica.md)

## Certificação codificada

O verificador testa 120 margens estritas para os oito segmentos internos, 16 margens para os segmentos extremos, e 120 determinantes de triplas de retas. O script ainda precisa ser executado em CI para confirmação de reprodutibilidade no pipeline.
