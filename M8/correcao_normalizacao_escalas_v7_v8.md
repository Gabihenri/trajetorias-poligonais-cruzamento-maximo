# M8 — correcao: escalas de v7 e v8 nao podem ser normalizadas independentemente

## 1. Correcao da afirmacao anterior

O arquivo `M8/sistema_conjunto_quatro_triplas_nao_concorrencia.md` indicou como proximo passo normalizar independentemente as escalas de (v_7) e (v_8), alegando invariancia das condicoes. Essa afirmacao e incorreta e deve ser retirada.

## 2. Motivo geometrico

Os vertices finais sao
[
P_7=P_6+v_7,qquad P_8=P_6+v_7+v_8.
]
Uma mudanca (v_7\mapsto c v_7), com (c>0), desloca (P_7), que e o inicio de (S_8), e altera o segmento (S_7). Uma mudanca (v_8\mapsto d v_8), com (d>0), altera o extremo de (S_8).

Embora as retas-suporte de cada vetor nao mudem quando se multiplica o vetor por escalar positivo, os segmentos finitos mudam. Cruzamento proprio exige que os parametros estejam estritamente entre 0 e 1; logo a admissibilidade nao e invariante a essas escalas independentes.

Em particular:
- (R_{17}=P_6) nao depende de (v_7), mas os parametros de intersecao com (S_7) dependem de sua escala;
- (R_{18}=P_7=P_6+v_7) depende de (v_7), portanto todo o bloco (S_8) tambem muda;
- a escala de (v_8) altera os parametros medidos em (S_8) e pode fazer um cruzamento sair do segmento.

## 3. Normalizacao que permanece valida

A multiplicacao simultanea de todos os vetores por um mesmo escalar positivo preserva todos os cruzamentos proprios e as condicoes de nao concorrencia. A normalizacao global ja usada na compactificacao, por exemplo
[
\max_i\|v_i\|=1,
]
e valida.

Tambem se pode fixar a escala de um vetor por uma normalizacao global de semelhanca, desde que a mesma transformacao seja aplicada a todos os vetores. Nao se pode, contudo, fixar separadamente (|v_7|) e (|v_8|) sem demonstrar uma simetria adicional.

## 4. Consequencia metodologica

A enumeracao dos 16 padroes de sinais dos denominadores continua valida como particao algébrica, mas nao se pode reduzir dimensao por normalizacao independente de (v_7,v_8). A viabilidade deve manter suas escalas reais ou usar variaveis de razao com as restricoes correspondentes explicitamente preservadas.

Nenhum padrao de sinais foi eliminado por esta correcao.
