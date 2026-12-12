# M19 — candidata exploratória e estado da verificação

**Classificação original: candidata computacional; estado superado pela certificação intervalar documentada em `M19/teorema_A19_sin_pi_10.md`.**

Data: 12/12/2026  
Branch: `integracao/quarto-publicacoes`

O experimento inicial identificou a configuração e os offsets apresentados abaixo. Naquele momento, as ordenações e os extremos eram apenas numéricos, e os determinantes não tinham certificado intervalar. Essa classificação exploratória foi correta para o estágio inicial, mas já não descreve o estado atual.

## Offsets da configuração agora certificada

```
(0, -2.0002173, 0.31148301, -1.9927603, 0.29839817,
 -2.02791376, 0.29105912, -1.99968357, 0.3026742,
 -2.00485254, 0.33445253, -1.99229475, 0.51963967,
 -1.9566011, 0.9074325, -1.11969173, 1.85908737,
 -0.07660003, 1.98449975)
```

Todos os decimais são interpretados como racionais exatos.

## Estado atualizado

- 969/969 determinantes de triplas certificados por intervalos racionais estritamente afastados de zero.
- 272/272 condições de ordenação nos suportes interiores certificadas por intervalos racionais com produto estritamente negativo.
- Os dois suportes extremos passaram nas comparações intervalares para os parâmetros finitos (t=-10) e (t=10).
- Verificador versionado: `M19/verificadores/verificar_M19_intervalos_racionais.py`.
- Demonstração e construção: `M19/teorema_A19_sin_pi_10.md`.

**Conclusão matemática documentada:** (A_{19}=\sin(\pi/10)), com máximo atingido.

**Nota de reprodução:** a lógica intervalar foi executada independentemente nesta investigação. A execução direta do arquivo versionado deve ainda ser registrada em ambiente limpo; não declarar que o script remoto foi executado diretamente.

A auditoria bibliográfica sobre a novidade do funcional angular permanece pendente. Nenhuma alteração foi feita em `main`.
