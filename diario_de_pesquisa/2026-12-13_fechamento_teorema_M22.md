# Fechamento do caso M22 — família perturbativa

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado matemático

Foi demonstrado:
\[
\boxed{A_{22}=\sin(\pi/11)}
\]
e o supremo não é atingido.

A construção anterior de uma testemunha isolada foi substituída por uma família de trajetórias com parâmetro \(\varepsilon>0\). Os 21 primeiros offsets racionais são mantidos fixos e \(c_{22}(\varepsilon)=6\varepsilon\). As direções são
\[
\theta_{2k+1}=k\pi/11,\qquad
\theta_{2k+2}=k\pi/11+\varepsilon,
\quad k=0,\ldots,10.
\]

## Estrutura da prova

1. A cota superior \(A_{22}\leq\sin(\pi/11)\) vem dos 11 segmentos ímpares.
2. No limite \(\varepsilon=0\), os 1540 determinantes de triplas de suportes excluem zero.
3. No mesmo limite, 380 desigualdades finitas garantem que todos os cruzamentos não consecutivos ficam além do vértice finito de cada segmento interno.
4. Nos dois segmentos extremos, 40 desigualdades garantem que os cruzamentos ficam depois do parâmetro inicial \(t=-11\).
5. Para cada par quase paralelo, a diferença de offsets é negativa. Assim, o parâmetro de seu cruzamento tende a \(+\infty\) em ambas as retas quando \(\varepsilon\to0^+\).
6. Por continuidade das desigualdades finitas e dos determinantes, existe \(\varepsilon_0>0\) tal que a trajetória é admissível para todo \(0<\varepsilon<\varepsilon_0\).
7. A menor distância angular projetiva entre segmentos não consecutivos é \(\pi/11-\varepsilon\), realizada pelo par de extremos \(S_{22},S_1\). Portanto \(a(P_\varepsilon)=\sin(\pi/11-\varepsilon)\) e o limite é \(\sin(\pi/11)\).
8. A prova combinatória anterior exclui a atingibilidade da cota superior.

## Certificação

Verificador:
M22/verificadores/verificar_M22_limite_parametrico.py

GitHub Actions:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064347525

Resultado em Python 3.13:
- 1540/1540 determinantes de triplas certificados como não nulos; margem inferior mínima 0.00292169326083632.
- 380/380 desigualdades interiores finitas certificadas; margem mínima 10.5236759506091.
- 40/40 desigualdades de extremos certificadas; margem mínima 0.260236857527945.
- 11/11 diferenças de offsets dos pares quase paralelos têm sinal estritamente negativo.

A execução integrada do workflow principal, incluindo M19, M21, M22 e o limite perturbativo de M22, também terminou com sucesso:
https://github.com/Gabihenri/trajetorias-poligonais-cruzamento-maximo/actions/runs/49064309268

## Arquivos publicados

- M22/teorema_A22_sin_pi_11.md — demonstração completa.
- M22/estado_parcial_M22.md — estado consolidado atualizado.
- M22/verificadores/verificar_M22_limite_parametrico.py — certificado racional intervalar.
- INDICE_MESTRE_E_ESTADO_DA_PESQUISA.md — linha M22 atualizada.

Nenhuma alteração foi feita em main; todos os arquivos foram publicados em integracao/quarto-publicacoes.

## Próxima etapa

M22 está fechado. A sequência é revisar a conjectura geral e avançar para M23, sem refazer os casos já certificados. Antes de generalizar, deve-se verificar se a construção perturbativa pode ser expressa em uma forma uniforme para M=2n e se as hipóteses de continuidade e sinais dos offsets podem ser demonstradas sem depender de busca numérica.
