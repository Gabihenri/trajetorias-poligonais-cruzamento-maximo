# Caso M=7

Resultado do funcional:
\[
A_7=\frac{\sqrt2}{2},
\]
com máximo atingido.

Linhas de investigação:
- determinantes de concorrência;
- identidades de Plücker;
- seção simétrica com direções \(\theta_i=(i-1)\pi/8\);
- enumeração exata de sinais e certificados de inviabilidade;
- classificação global de tipos de ordem.

A seção simétrica foi registrada com 126 assinaturas/componentes, mas a exaustividade global não está demonstrada. Ver [auditoria e pendências](../problemas_abertos/AUDITORIA_E_PENDENCIAS.md).

## Normalização geral por tipos de ordem

A investigação algébrica na normalização \(0<p<1<q<r<s<v\) chegou a uma classificação completa dos padrões de sinais dos 35 determinantes: 15 implicações necessárias deixam 63 assinaturas, e cada uma possui testemunha racional exata. As testemunhas estão em [63_assinaturas_racionais.csv](63_assinaturas_racionais.csv); o filtro reproduzível está em [reconstruir_regras_sinais_externos.py](verificadores/reconstruir_regras_sinais_externos.py).

Isso ainda não classifica componentes globais nem substitui a auditoria das condições de interioridade e da cobertura de todos os tipos de ordem.


## Interioridade geométrica das 63 testemunhas

A dualidade Q_i=(t_i,z_i) ↔ L_i: y=t_i x-z_i permite testar diretamente se cada cruzamento não consecutivo cai dentro dos segmentos finitos. Para cada segmento interno i=2,...,6 foram verificadas as quatro interseções com retas não adjacentes: 20 condições estritas por testemunha, 1.260 no total, todas satisfeitas por aritmética racional exata. O verificador está em verificadores/verificar_interioridade_63.py e a demonstração em demonstracoes/interioridade_geometrica_63_testemunhas.md. Os extremos livres dos segmentos L_1 e L_7 podem ser escolhidos além dos cruzamentos finitos. As 63 testemunhas são, portanto, geometricamente realizáveis. Isso não prova exaustividade global nem que existam 63 componentes conexas.
