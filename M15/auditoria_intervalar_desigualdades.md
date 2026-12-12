# M15 — certificado completo de incidência e não concorrência

Data: 11/12/2026

## Resultado reproduzível

O verificador único `M15/verificadores/verificar_M15_completo.py` certifica, por aritmética intervalar racional exata:

- **338/338 desigualdades estritas** que ordenam os cruzamentos ao longo dos suportes;
- **455/455 determinantes de triplas** de retas-suporte com intervalos que excluem zero.

A decisão é feita com `fractions.Fraction`; os decimais impressos são apenas resumos. O programa usa a fórmula de Machin para limitar pi e séries alternadas de Taylor para seno e cosseno. Os restos são limitados pelo primeiro termo omitido.

Reprodução, sem dependências externas:

```bash
python M15/verificadores/verificar_M15_completo.py
```

## Tradução geométrica para uma trajetória finita

Sejam os suportes
[
L_i:-\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/16,
\quad i=1,\ldots,15.
]
Defina os 14 vértices internos por
[
P_i=L_i\cap L_{i+1},\qquad i=1,\ldots,14.
]

Para cada suporte interno (L_i), (2\leq i\leq14), as 24 desigualdades correspondentes colocam cada interseção com um suporte não consecutivo estritamente entre (P_{i-1}) e (P_i). Para (L_1), as 13 desigualdades colocam todas as interseções não consecutivas na semirreta de (L_1) que parte de (P_1); escolhe-se (P_0\in L_1) suficientemente distante nessa direção. Analogamente, escolhe-se (P_{15}\in L_{15}) suficientemente distante de (P_{14}) para incluir todas as interseções de (L_{15}) com (L_1,\ldots,L_{13}).

Assim, cada par de segmentos não consecutivos cruza propriamente no interior de ambos os segmentos. A contagem das condições é
[
13\cdot24+13+13=338.
]

Os 455 determinantes não nulos excluem concorrência de quaisquer três suportes. Como as direções são distintas módulo pi, os suportes são dois a dois não paralelos; portanto, todos os cruzamentos são distintos e nenhum cruzamento coincide com um vértice interno. Não há suportes coincidentes nem sobreposição colinear.

## Conclusão para M15

A construção é admissível. As direções dos segmentos são (	heta_i=(i-1)\pi/16). Para pares não consecutivos, a menor separação angular projetiva é (\pi/8), logo
[
a(P)=\sin(\pi/8).
]
A cota geral já fornece (A_{15}\leq\sin(\pi/8)). A construção certificada fornece a desigualdade oposta e atinge o valor. Portanto,
[
\boxed{A_{15}=\sin(\pi/8),\quad\text{máximo atingido}.}
]

## Escopo

Este certificado fecha a admissibilidade da configuração específica apresentada em `M15/teorema_A15_candidato_sin_pi_8.md`. Não classifica todas as configurações possíveis, nem prova unicidade da construção. A auditoria bibliográfica de novidade permanece uma tarefa separada.
