# Caso M=7

Resultado do funcional:
\[
A_7=\frac{\sqrt2}{2},
\]
atingibilidade ainda não decidida.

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


## Formulação global corrigida — 2026-12-11

A redução anterior que substituía cada inclinação por sua posição inteira não preservava os denominadores das abscissas de interseção e, portanto, não era um filtro global por ordem. Foi substituída pela formulação semialgébrica com inclinações reais variáveis em [formulacao_semialgebrica_global_inclinacoes.md](demonstracoes/formulacao_semialgebrica_global_inclinacoes.md).

Para cada uma das 2.520 células de ordem e 32 orientações, o sistema contém 40 desigualdades bilineares estritas de interioridade e 35 condições de não concorrência. A formulação está estabelecida; sua decisão exaustiva ainda não foi executada. Os geradores que fixam as inclinações em posições inteiras são apenas testes de uma seção particular, não certificados de cobertura global.


## Redução por simetria — 2026-12-11

A reversão da trajetória, acompanhada da normalização da orientação horizontal, induz uma involução nas 2.520 ordens de inclinação. O verificador registra 24 ordens fixas e 1.248 órbitas de tamanho dois, totalizando 1.272 órbitas. Isso reduz a enumeração por simetria sem substituir inclinações reais por posições inteiras. Ver demonstracao [reducao_simetria_reversao.md](demonstracoes/reducao_simetria_reversao.md) e script [simetria_reversao_ordens.py](verificadores/simetria_reversao_ordens.py). A redução não decide realizabilidade das órbitas.


## Valor do supremo fechado — 2026-12-11

A cota superior A_7 <= sqrt(2)/2 decorre dos quatro segmentos ímpares S_1,S_3,S_5,S_7, cujas direções são duas a duas não consecutivas no círculo projetivo. A cota inferior decorre da truncagem dos sete primeiros segmentos da família admissível de M=8: remover um segmento preserva a admissibilidade e o mínimo angular sobre um subconjunto de pares não pode diminuir. Assim, A_7=sqrt(2)/2. Esta prova não decide atingibilidade. Ver [demonstração por restrição da família M8](demonstracoes/valor_A7_por_restricao_de_M8.md).
