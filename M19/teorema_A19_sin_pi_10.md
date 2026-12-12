# M19 — certificação racional intervalar da construção

Data: 12/12/2026  
Branch: `integracao/quarto-publicacoes`

## Enunciado

Para a trajetória de 19 segmentos, a cota angular geral dá
\[
A_{19}\leq \sin(\pi/10).
\]
A construção abaixo fornece uma trajetória admissível cujas direções têm menor separação projetiva entre segmentos não consecutivos igual a \(\pi/10\). Portanto, uma vez certificada a admissibilidade, segue a igualdade com máximo atingido.

## Suportes e offsets

Considere 19 retas
\[
L_i:\ -\sin(\theta_i)x+\cos(\theta_i)y=c_i,
\qquad \theta_i=(i-1)\pi/20,
\]
com offsets racionais exatos
\[
(c_1,\ldots,c_{19})=
\begin{aligned}[t]
(&0,-2.0002173,0.31148301,-1.9927603,0.29839817,\\
&-2.02791376,0.29105912,-1.99968357,0.3026742,\\
&-2.00485254,0.33445253,-1.99229475,0.51963967,\\
&-1.9566011,0.9074325,-1.11969173,1.85908737,\\
&-0.07660003,1.98449975).
\end{aligned}
\]
Cada decimal finito é interpretado como fração racional, não como aproximação flutuante.

Defina os vértices internos por \(P_i=L_i\cap L_{i+1}\), para \(i=1,\ldots,18\). Nos suportes extremos, escolha os parâmetros \(t=-10\) em \(L_1\) e \(t=10\) em \(L_{19}\), na parametrização
\[
X_i(t)=c_i(-\sin\theta_i,\cos\theta_i)+t(\cos\theta_i,\sin\theta_i).
\]

## Certificados intervalares

Foi implementada aritmética intervalar com extremos racionais. Os limites de \(\pi\) são obtidos pela fórmula de Machin com séries alternadas de \(\arctan\); seno e cosseno são limitados por séries de Taylor alternadas, reduzindo os argumentos a \([0,\pi/2]\). Todas as decisões de sinal são feitas por comparações entre frações exatas.

Resultados da reprodução independente dessa rotina:

- **969/969 determinantes de triplas** de suportes têm intervalos estritamente separados de zero. Assim, não há concorrência de três suportes.
- **272/272 desigualdades de ordenação interiores** têm o produto dos dois fatores de posição estritamente negativo. Portanto, cada interseção de um suporte interior com qualquer suporte não adjacente está estritamente entre seus dois vértices adjacentes.
- **Suporte extremo esquerdo:** todos os cruzamentos exigidos estão estritamente entre o parâmetro \(-10\) e o vértice \(L_1\cap L_2\).
- **Suporte extremo direito:** todos os cruzamentos exigidos estão estritamente entre o vértice \(L_{18}\cap L_{19}\) e o parâmetro \(10\).

Menor margem inferior certificada entre os determinantes: aproximadamente \(0.010801714359816554\). As margens das ordenações também são estritamente positivas após inverter o sinal do produto, sendo a menor aproximadamente \(153.38046229655984\).

## Conclusão geométrica e angular

As direções dos suportes são distintas módulo \(\pi\), logo os suportes não são paralelos nem coincidentes. A ausência de concorrência tripla e as condições estritas de posição garantem que todos os pares de segmentos não consecutivos se cruzam propriamente em pontos distintos; portanto a trajetória finita é admissível.

A menor separação angular projetiva entre segmentos não consecutivos é \(2\pi/20=\pi/10\). Logo a construção atinge \(\sin(\pi/10)\). Combinando com a cota superior geral:

\[
\boxed{A_{19}=\sin(\pi/10),\quad\text{máximo atingido}.}
\]

## Verificador e reprodução

Verificador: `M19/verificadores/verificar_M19_intervalos_racionais.py`.

Comando:
```bash
python M19/verificadores/verificar_M19_intervalos_racionais.py
```

**Nota de proveniência:** os cálculos intervalares foram executados nesta investigação por uma implementação independente equivalente e produziram as contagens e margens acima. O arquivo de verificação foi então versionado; sua execução direta a partir do arquivo remoto ainda deve ser registrada em uma sessão de reprodução limpa. Não confundir a reprodução da lógica com a execução direta do artefato versionado.

## Escopo

Este resultado resolve o valor de \(A_{19}\) e a atingibilidade para esta definição de admissibilidade. Não classifica todas as configurações extremizantes, não prova unicidade e não encerra a auditoria bibliográfica sobre a novidade do funcional angular.
