# Demonstração geral de A_M e auditoria de orientação

Data: 13/12/2026  
Branch de trabalho: integracao/quarto-publicacoes

## Resultado matemático

Foi obtida uma demonstração uniforme para todo \(M\geq3\):
\[
A_M=\sin\left(\frac{\pi}{\lceil M/2\rceil}\right).
\]
Para \(M\) ímpar, uma construção tangencial explícita atinge o máximo. Para \(M\) par, uma família perturbativa tangencial aproxima o supremo, e um argumento de fase prova que ele não é atingido.

A prova completa está em TEOREMA_GERAL_VALOR_EXATO_A_M.md. Ela usa:
- cota superior pelas direções dos segmentos ímpares;
- suportes tangentes a um círculo de raio 3, com offsets alternados;
- identidade algébrica de resíduos para admissibilidade no caso ímpar;
- ordem angular das normais para admissibilidade no caso par;
- argumento combinatório de fase e emparelhamento para não atingibilidade no caso par.

## Correção de auditoria — orientação tangencial

Foi detectada uma inconsistência de sinal em versões iniciais dos textos M25–M28: o vetor tangente orientado era o oposto daquele compatível com a fórmula \(\tau=3\tan(\Delta/2)\) e com os extremos escolhidos.

Convenção corrigida:
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
V_i=(-1)^i(\cos\theta_i,\sin\theta_i).
\]
Então \(V_i\) é a rotação positiva de 90 graus de \(N_i\), e
\[
X_i(\tau)=3N_i+\tau V_i,\qquad
\tau_{ij}=3\tan(\Delta_{ij}/2).
\]
Os quatro teoremas M25–M28 e seus estados foram corrigidos na branch de trabalho. Os suportes e os pontos geométricos definidos como \(X_1(R)\) e \(X_M(-R)\) permanecem os mesmos quando a orientação do parâmetro é trocada junto com o sinal do vetor.

A auditoria mostrou que a CI individual desses casos verifica desigualdades escalares/resíduos, não a orientação dos parâmetros; por isso a prova geométrica foi corrigida explicitamente nos textos. A demonstração geral fornece agora uma prova independente e uniforme.

## Regressão computacional

O script verificadores/verificar_lema_residuos_teorema_geral.py verificou exatamente a identidade de resíduos para \(n=2,\ldots,10000\). CI Python 3.13: PASS, run 49066162210.

A CI é apenas regressão finita. A validade universal decorre da identidade algébrica por paridade apresentada no teorema.

## Integridade de branches

Uma atualização anterior de auditoria foi enviada por engano ao branch padrão main porque a chamada de atualização omitiu o parâmetro de branch. O conteúdo dos oito arquivos M25–M28 afetados foi imediatamente restaurado ao estado anterior; as correções definitivas foram então aplicadas explicitamente apenas em integracao/quarto-publicacoes. A branch main recebeu commits de restauração, mas não mantém as alterações de orientação.
