# M27 — demonstração por construção tangencial

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado

\[
\boxed{A_{27}=\sin(\pi/14)}
\]
O máximo é atingido.

## Construção

\[
\theta_i=(i-1)\pi/28,\qquad c_i=3(-1)^{i-1}.
\]
Os suportes são \(L_i:-\sin\theta_i x+\cos\theta_i y=c_i\). Após multiplicação alternada das equações, todos são tangentes ao círculo de raio 3, com normais \(N_i\) de ângulos
\[
\phi_i=\pi/2+(i-1)29\pi/28.
\]
Os vértices internos são \(P_i=L_i\cap L_{i+1}\), e os extremos são \(P_0=X_1(30)\), \(P_{27}=X_{27}(-30)\).

## Admissibilidade

O parâmetro de interseção de \(L_i,L_j\), na parametrização tangencial de \(L_i\), é
\[
\tau_{ij}=3\tan(r\pi/56),
\]
onde \(r\) é o resíduo assinado de \(29(j-i)\) módulo 56.

Para pares consecutivos, \(r=\pm27\), logo os vértices estão nos parâmetros \(\pm3\cot(\pi/56)\), com módulo maior que 30. Para pares não consecutivos, os 25 resíduos correspondentes têm módulo no máximo 26, logo
\[
|\tau_{ij}|\leq3\cot(\pi/28)<30.
\]
Assim, todos os cruzamentos não consecutivos ficam estritamente entre os extremos dos segmentos. Não há suportes paralelos, pois \(28\nmid j-i\) para diferenças até 26. Não há concorrências triplas, pois três tangentes distintas a um círculo não são concorrentes. Portanto a trajetória é admissível.

As desigualdades trigonométricas e a lista de resíduos são verificadas por aritmética racional em M27/verificadores/verificar_M27_tangentes_circulo.py.

## Valor angular

As direções dos segmentos são igualmente espaçadas por \(\pi/28\). Entre pares não consecutivos, a menor distância angular projetiva é \(2\pi/28=\pi/14\), atingida por diferenças de índice 2 ou 26. Logo a construção atinge \(a(P)=\sin(\pi/14)\). A cota superior vem dos 14 segmentos ímpares.

## Arquivos

- Demonstração: M27/teorema_A27_sin_pi_14.md
- Verificador: M27/verificadores/verificar_M27_tangentes_circulo.py
- Workflow: .github/workflows/verify-m27.yml

CI Python 3.13: PASS — execução 49065683748. O verificador confirmou as cotas racionais e os 25 resíduos não consecutivos.

Nenhuma alteração em main.


## Convenção de orientação tangencial — correção de auditoria

Use
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^i(\cos\theta_i,\sin\theta_i),\qquad
X_i(\tau)=3N_i+\tau U_i.
\]
Assim \(U_i\) é a rotação positiva de 90 graus de \(N_i\), e \(\tau_{ij}=3\tan(\Delta_{ij}/2)\). A orientação tangencial oposta foi substituída no teorema completo; os extremos \(P_0=X_1(30)\), \(P_{27}=X_{27}(-30)\) ficam consistentes.
