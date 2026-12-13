# M8 — acoplamento dos intervalos pelos vértices compartilhados

## 1. Parâmetros dos extremos

Para j=4,...,8, escreva:
Lj(t)=Xj+t dj, dj=Yj-Xj.

Como Xj,Yj são pontos interiores distintos de Sj, os dois extremos P_{j-1},P_j têm parâmetros reais:
λj = ((P_{j-1}-Xj)·dj)/(dj·dj),
μj = ((P_j-Xj)·dj)/(dj·dj).

O intervalo de parâmetros do segmento completo é:
[ell_j,r_j]=[min(λj,μj),max(λj,μj)].
Como Xj,Yj são interiores, os parâmetros 0 e 1 ficam estritamente entre λj e μj:
ell_j<0<1<r_j.

## 2. Igualdades dos vértices compartilhados

A cadeia de segmentos impõe:
P4=X4+μ4 d4=X5+λ5 d5,
P5=X5+μ5 d5=X6+λ6 d6,
P6=X6+μ6 d6=X7+λ7 d7,
P7=X7+μ7 d7=X8+λ8 d8.

Essas quatro igualdades vetoriais (oito equações escalares) acoplam os intervalos dos cinco segmentos. Portanto os parâmetros extremos não podem ser escolhidos independentemente.

## 3. Condições dos seis cruzamentos não consecutivos finais

Para j<k, com suportes não paralelos, os parâmetros da interseção são:
t_jk=[Xk-Xj,dk]/[dj,dk],
t_kj=[Xk-Xj,dj]/[dj,dk].

O cruzamento próprio dos segmentos completos exige:
min(λj,μj)<t_jk<max(λj,μj),
min(λk,μk)<t_kj<max(λk,μk).

As seis condições a impor são para:
(4,6), (4,7), (4,8), (5,7), (5,8), (6,8).

Essas condições devem ser combinadas com as quatro igualdades dos vértices compartilhados e com a ordem dos parâmetros a_j,b_j dos cruzamentos com S1,S2.

## 4. Status

Foi obtida uma formulação finita explícita do acoplamento geométrico. Ainda não se resolveu o sistema semialgébrico nem se derivou contradição. A formulação não autoriza tratar λj,μj como variáveis independentes: as igualdades vetoriais da cadeia são essenciais.

## 5. Próximo alvo

Substituir Xj=(-a_j U,0), Yj=(-b_j V cosδ,b_j V sinδ) nas igualdades da cadeia. Eliminar as coordenadas dos vértices compartilhados e obter condições apenas nos parâmetros a_j,b_j,λ_j,μ_j,U,V,δ. Em seguida combinar com os seis pares não consecutivos finais.
