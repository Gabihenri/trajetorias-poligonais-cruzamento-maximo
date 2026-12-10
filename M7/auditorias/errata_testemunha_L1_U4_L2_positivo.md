# Errata — testemunha anterior não é geometricamente admissível (M=7)

## Correção necessária

O arquivo `M7/testemunhas/testemunha_L1_U4_L2_positivo.md` apresentou os parâmetros
[
(p,q,r,s,v)=\left(\frac12,2,3,4,5\right),quad
(a,b,h)=\left(\frac{53}{10},\frac{399}{50},\frac{18}{5}\right),quad c=\frac{46}{5}.
]

A compatibilidade dos limites das cadeias foi calculada corretamente:
[
\max(L_1,L_2)=\frac{87}{10}<\frac{46}{5}<\frac{399}{40}=\min_j U_j.
]
Entretanto, isso não certifica os cruzamentos próprios entre todos os pares de segmentos não consecutivos.

## Auditoria exata dos determinantes

Recalculando os 35 determinantes
[
E_{ijk}=(t_k-t_i)(z_j-z_i)-(t_j-t_i)(z_k-z_i)
]
com aritmética racional exata, todos são não nulos, mas
[
\min_{i<j<k}|E_{ijk}|=\frac1{100},
]
atingido em (E_{126}=1/100). A afirmação anterior de que o mínimo era (3/50) estava incorreta.

## Auditoria geométrica dos segmentos

Para os seis segmentos (S_i=Q_iQ_{i+1}), foram testados os dez pares não consecutivos usando os quatro predicados de orientação. Resultado: **0 dos 10 pares** satisfazem o critério de cruzamento próprio
[
\operatorname{orient}(A,B,C)\operatorname{orient}(A,B,D)<0,
\quad
\operatorname{orient}(C,D,A)\operatorname{orient}(C,D,B)<0.
]

Logo, a configuração não é uma trajetória com cruzamento máximo. Ela só demonstra a compatibilidade numérica dos limites (L_i,U_j), dentro da formulação parcial considerada.

## Consequência para a pesquisa

1. Retirar esta configuração da lista de testemunhas geométricas admissíveis.
2. Não usar este exemplo para afirmar que (L_2<T_{137}) é dispensável em assinaturas geometricamente realizáveis.
3. Preservar apenas a conclusão algébrica: as condições constantes e a compatibilidade dos limites (L_i<U_j), isoladamente, não substituem a verificação dos sinais dos determinantes e dos cruzamentos próprios.
4. Toda testemunha futura deve passar por dois testes independentes: (i) determinantes não nulos e (ii) cruzamento próprio de cada par não consecutivo.

Esta errata substitui as afirmações geométricas incorretas do documento de testemunha anterior.
