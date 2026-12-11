# Ramo S2 — testemunha racional para viabilidade das cinco condições lineares de lado

## Objetivo

Testar se as cinco condições lineares que exigem que P1 e P2 estejam em lados opostos das retas móveis S4,...,S8 já são incompatíveis.

Não são. Existe uma testemunha racional simples.

## Parâmetros-limite

Escolha:
\[
\beta=1,\quad\gamma=1,\quad\delta=-1,\quad\eta=1.
\]
Esses sinais satisfazem as restrições necessárias já provadas no ramo (com alpha<0).

## Vetores de primeira ordem

Use:
\[
\begin{aligned}
U_1&=(0,0),&U_2&=(1,0),\\
U_4&=(2/5,0),&U_6&=(3/5,0),\\
U_7&=(1/4,0),&U_8&=(1/4,0).
\end{aligned}
\]
As demais variáveis não entram nas cinco expressões examinadas.

## Coeficientes

Usando as fórmulas de primeira ordem do arquivo
\texttt{ramo\_S2\_condicoes\_primeira\_ordem\_cruzamento\_S2\_retas\_moveis.md}, obtém-se:

| Segmento | L_{j1} | L_{j2} | Produto |
|---|---:|---:|---:|
| S4 | -2/5 | 3/5 | -6/25 |
| S5 | 2/5 | -3/5 | -6/25 |
| S6 | -3/5 | 2/5 | -6/25 |
| S7 | 3/5 | -2/5 | -6/25 |
| S8 | -1/2 | 3/2 | -3/4 |

Todos os produtos são estritamente negativos. Portanto, as cinco condições lineares consideradas são simultaneamente satisfeitas.

## Limite lógico essencial

Isto **não** demonstra que S2 cruza propriamente os segmentos S4,...,S8. Para uma interseção ser própria, é necessário verificar os dois testes de separação:
1. os extremos de S2 devem estar em lados opostos da reta de Sj;
2. os extremos de Sj devem estar em lados opostos da reta de S2.

A tabela verifica somente o primeiro teste. O segundo envolve ordens diferentes em epsilon, pois alguns extremos de Sj também convergem a Q. Além disso, continuam pendentes os outros cruzamentos obrigatórios, a distinção dos 21 pontos e a ausência de concorrências triplas.

## Conclusão

- Sistema das cinco condições lineares de um lado: **viável**, com testemunha racional explícita.
- Cruzamentos próprios completos S2 x Sj: **não verificados**.
- Trajetória completa de oito segmentos: **em aberto**.

A próxima etapa deve calcular o segundo teste de separação com a ordem correta em epsilon, sem promover esta testemunha parcial a uma construção admissível.
