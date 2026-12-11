# M=7 — redução exata por reversão da trajetória

## 1. Simetria geométrica

Dada uma trajetória P_0,...,P_7, sua reversa é P'_k=P_{7-k}. O segmento novo S'_i coincide geometricamente com o segmento antigo S_{8-i}, apenas com orientação invertida. Pares consecutivos e não consecutivos correspondem bijetivamente; cruzamentos próprios, pontos distintos, ausência de concorrência tripla e o conjunto de ângulos entre suportes são preservados. Portanto, a(P')=a(P).

## 2. Ação nas ordens

Se pi=(pi_1,...,pi_7) lista os rótulos em ordem crescente de inclinação, a reversão troca cada rótulo i por 8-i: rho(pi)=(8-pi_1,...,8-pi_7). A normalização exige pos(1)<pos(3). Se rho não satisfaz isso, a reflexão horizontal x -> -x troca t por -t e inverte a ordem crescente. Defina R(pi)=rho(pi) quando rho satisfaz a normalização; caso contrário, R(pi)=rev(rho(pi)).

## 3. Contagem exata

O verificador verificadores/simetria_reversao_ordens.py enumera as 2.520 ordens normalizadas e verifica R(R(pi))=pi. Resultado: 24 ordens fixas, 1.248 órbitas de tamanho 2 e 1.272 órbitas no total. Uma classificação invariante pela reversão pode, portanto, trabalhar com 1.272 representantes, mantendo as 24 ordens fixas.

## 4. Limite lógico

Esta redução não afirma que as 1.272 órbitas sejam geometricamente realizáveis. Apenas identifica ordens equivalentes por uma simetria verdadeira. As inclinações continuam variáveis reais; não se substituem diferenças por posições inteiras. A redução preserva a admissibilidade e o funcional.
