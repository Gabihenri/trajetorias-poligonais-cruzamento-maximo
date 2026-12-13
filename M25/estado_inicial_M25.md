# M25 — resultado exato demonstrado

Data: 13/12/2026  
Branch: integracao/quarto-publicacoes

## Resultado

\[
\boxed{A_{25}=\sin(\pi/13)}
\]
e o máximo é atingido.

## Construção

\[
\theta_i=(i-1)\pi/26,\qquad c_i=3(-1)^{i-1}.
\]
Os suportes são
\[
L_i:-\sin\theta_i\,x+\cos\theta_i\,y=c_i.
\]
Após multiplicar a equação de cada suporte por \((-1)^{i-1}\), todos se tornam tangentes ao círculo de raio 3, com normais de ângulos
\[
\phi_i=\pi/2+(i-1)27\pi/26.
\]
Os vértices internos são \(P_i=L_i\cap L_{i+1}\); os extremos são \(P_0=X_1(30)\) e \(P_{25}=X_{25}(-30)\), na parametrização tangencial \(X_i(\tau)=3N_i+\tau U_i\).

## Prova de admissibilidade

Para o cruzamento de \(L_i,L_j\), com \(m=j-i\), o parâmetro tangencial é
\[
\tau_{ij}=3\tan(27m\pi/52).
\]
Para pares consecutivos, os parâmetros dos vértices são \(\pm3\cot(\pi/52)\), cujo módulo é maior que 30. Para pares não consecutivos, \(2\leq|m|\leq24\), os resíduos de \(27m\) módulo 52 têm representante assinado de módulo no máximo 24. Logo
\[
|\tau_{ij}|\leq3\tan(6\pi/13)<30.
\]
Assim todos os cruzamentos não consecutivos ficam estritamente dentro de cada segmento, inclusive nos suportes terminais com extremos em \(+30\) e \(-30\).

Todos os suportes são tangentes ao mesmo círculo. Não há três tangentes concorrentes; além disso, nenhum par é paralelo, pois 26 não divide qualquer diferença \(m\in\{1,\ldots,24\}\). Logo todos os cruzamentos existem e são distintos.

As duas desigualdades trigonométricas foram verificadas por limites racionais elementares no script M25/verificadores/verificar_M25_tangentes_circulo.py:
- \(\tan(\pi/52)<1/10\), usando \(\sin x<x\) e \(\cos x>1-x^2/2\);
- \(\tan(6\pi/13)<10\), usando \(\cos(6\pi/13)=\sin(\pi/26)>1/10\).

## Valor angular

A distância angular projetiva entre \(S_i,S_j\) é
\[
\frac{\pi}{26}\min(|i-j|,26-|i-j|).
\]
Para pares não consecutivos, o mínimo é \(\pi/13\), atingido quando \(|i-j|=2\) ou 24. A cota superior vem dos 13 segmentos ímpares. Portanto \(A_{25}=\sin(\pi/13)\), com máximo atingido.

## Arquivos e CI

- Demonstração: M25/teorema_A25_sin_pi_13.md
- Verificador: M25/verificadores/verificar_M25_tangentes_circulo.py
- Workflow: .github/workflows/verify-m25.yml

CI Python 3.13: PASS — execução 49065308234. O verificador confirmou os limites racionais, os 23 resíduos não consecutivos e as desigualdades estritas dos parâmetros.

Nenhuma alteração em main.


## Convenção de orientação tangencial — correção de auditoria

Para manter os extremos \(P_0=X_1(30)\) e \(P_{25}=X_{25}(-30)\) e obter a fórmula positiva do parâmetro, a convenção correta é
\[
N_i=(-1)^{i-1}(-\sin\theta_i,\cos\theta_i),\qquad
U_i=(-1)^i(\cos\theta_i,\sin\theta_i).
\]
Então \(U_i\) é a rotação positiva de 90 graus de \(N_i\), e
\[
X_i(\tau)=3N_i+\tau U_i,\qquad
\tau_{ij}=3\tan(\Delta_{ij}/2).
\]
A versão anterior do vetor tangente tinha o sinal oposto e foi corrigida no teorema completo. Os suportes, offsets e pontos geométricos extremos permanecem os mesmos.
